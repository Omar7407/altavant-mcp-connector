"""Set up Altavant in local Codex. Python 3.9+, standard library only."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import threading

KB, CRM = "altavant", "twenty"
URLS = {
    KB: "https://yufdgaslcqtspshcqpxp.supabase.co/functions/v1/altavant-mcp",
    CRM: "https://crm.omarelkateb.com/mcp",
}
TOOLS = ["find_records", "search_records", "group_records", "list_object_metadata_names",
         "get_object_metadata", "get_field_metadata", "create_records", "update_record"]
SHA = "6e9dbde1058e85c94651556250a2dd3f7f9a0fe30a1aac118215cd2d497acd8e"
HOME = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser().resolve()
SKILL = HOME / "skills" / "altavant-sales" / "SKILL.md"


class Stop(Exception):
    pass


def check(ok, reason):
    if not ok:
        raise Stop(reason)


def binary():
    for exe in [shutil.which("codex"), "/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex",
                "/Applications/Codex.app/Contents/Resources/codex"]:
        if exe and Path(exe).is_file():
            if all(subprocess.run([exe, *cmd.split(), "--help"], capture_output=True).returncode == 0
                   for cmd in ("mcp login", "app-server")):
                return exe
    raise Stop("Update local Codex to a version with MCP login and app-server, then retry.")


class Codex:
    """Use Codex's own local JSON-RPC client. Never read or copy saved tokens."""
    def __enter__(self):
        self.p = subprocess.Popen([CLI, "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, text=True, encoding="utf-8")
        self.timer = threading.Timer(120, self.p.kill)
        self.timer.start()
        self.seq = 0
        try:
            self.rpc("initialize", clientInfo={"name": "altavant_setup", "version": "1.0"},
                     capabilities={"experimentalApi": True})
            self.p.stdin.write('{"method":"initialized"}\n')
            self.p.stdin.flush()
            return self
        except BaseException:
            self.__exit__()
            raise

    def __exit__(self, *args):
        self.timer.cancel()
        self.p.terminate()
        try:
            self.p.wait(timeout=3)
        except subprocess.TimeoutExpired:
            self.p.kill()
            self.p.wait()

    def rpc(self, method, **args):
        self.seq += 1
        self.p.stdin.write(json.dumps(dict(id=self.seq, method=method, params=args)) + "\n")
        self.p.stdin.flush()
        for line in self.p.stdout:
            msg = json.loads(line)
            if "method" in msg or msg.get("id") != self.seq:
                continue
            check("result" in msg, "Codex could not run " + method + ". Check client support and permissions.")
            return msg["result"]
        raise Stop("Codex timed out or exited during " + method)

    def call(self, name, tool, **args):
        reply = self.rpc("mcpServer/tool/call", threadId=self.tid, server=name, tool=tool, arguments=args)
        check(not reply.get("isError"), name + " failed " + tool + ". Check sign-in and permissions.")
        return json.loads(reply["content"][0]["text"])


def entries():
    result = subprocess.run([CLI, "mcp", "list", "--json"], capture_output=True, timeout=45)
    check(result.returncode == 0, "Cannot inspect Codex MCP configuration.")
    return {x["name"]: x for x in json.loads(result.stdout)}


def reuse_names(items):
    global KB, CRM, URLS
    targets = {}
    for default, url in URLS.items():
        matches = [name for name, item in items.items() if item["transport"].get("url") == url]
        check(len(matches) <= 1, "Duplicate entries for " + default + ". Resolve them before setup.")
        name = matches[0] if matches else default
        check(name not in targets and name.replace("-", "").replace("_", "").isalnum()
              and not name.startswith("-"), "Conflicting server names. Check your MCP settings.")
        targets[name] = url
    URLS = targets
    KB, CRM = targets


def preflight(items):
    for name, url in URLS.items():
        for key, item in items.items():
            t = item["transport"]
            if key != name:
                check(str(t.get("url", "")).rstrip("/") != url, name + " already has an alias. Check it manually.")
                continue
            check(item["enabled"] and t.get("url") == url and t["type"] == "streamable_http"
                  and not any(v for k, v in t.items() if "header" in k or "bearer" in k),
                  name + " has different settings or is disabled. Left unchanged.")
    check(not SKILL.is_symlink() and not SKILL.parent.is_symlink(), "Existing skill link left untouched.")
    if SKILL.exists():
        check(hashlib.sha256(SKILL.read_bytes()).hexdigest() == SHA, "Different sales skill left untouched.")
    elif SKILL.parent.exists():
        check(not any(SKILL.parent.iterdir()), "Existing skill directory left untouched.")


def configure():
    items = entries()
    preflight(items)
    missing = [n for n in URLS if n not in items]
    if missing:
        with Codex() as client:
            for n in missing:
                value = {"url": URLS[n]}
                if n == CRM:
                    value["enabled_tools"] = TOOLS
                check(n not in entries(), "Configuration changed during setup. Retry.")
                result = client.rpc("config/value/write", keyPath="mcp_servers." + n,
                                    mergeStrategy="upsert", value=value)
                check(result["status"] == "ok", n + " configuration needs review.")
                print("Configured", n)
    items = entries()
    preflight(items)
    for n in URLS:
        check(n in items, "Missing connection " + n)
        if items[n].get("auth_status") not in ("o_auth", "oauth"):
            print("Sign in through the browser for", n, "using your Altavant Microsoft account.", flush=True)
            result = subprocess.run([CLI, "mcp", "login", n], stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL, timeout=360)
            check(result.returncode == 0, "Login incomplete. Run codex mcp login " + n + " locally, then retry.")


def verify(install):
    with Codex() as client:
        cwd = os.getcwd()
        client.tid = client.rpc("thread/start", cwd=cwd, ephemeral=True)["thread"]["id"]
        servers = {}
        cursor = None
        while True:
            page = client.rpc("mcpServerStatus/list", threadId=client.tid, cursor=cursor)
            servers.update({s["name"]: s["tools"] for s in page["data"]})
            cursor = page.get("nextCursor")
            if not cursor:
                break
        for name, required in [(KB, {"search", "read"}), (CRM, {"find_records"})]:
            check(required <= set(servers.get(name, {})), name + " tools missing. Check login or restart Codex.")
        if set(servers[CRM]) != set(TOOLS):
            print("Existing Twenty tool selection differs from the sales default. Review permissions.")
        print("Twenty tools available:", len(servers[CRM]))
        result = client.call(KB, "search", question="apparel inventory counting")
        hits = result["products"] or result["history"]
        check(hits, "No matches in knowledge check.")
        rid = hits[0]["id"]
        for section in [rid, "guidance.altavant_knowledge", "guidance.outreach_voice", "guidance.altavant_sales"]:
            r = client.call(KB, "read", section_id=section)
            check(r["status"] == "found" and r["record"]["id"] == section and r["record"].get("text"),
                  "Knowledge read failed for " + section)
        data = r["record"]["text"].encode("utf-8")
        check(hashlib.sha256(data).hexdigest() == SHA, "Skill version mismatch. Fetch the current setup guide.")
        print("PASS knowledge search, record", rid, "and three guidance reads")
        crm = client.call(CRM, "find_records", objectName="company", select=["id"], limit=1)
        check(crm.get("success") and crm["result"].get("records")
              and crm["result"]["records"][0].get("id"), "Could not verify a CRM company read.")
        print("PASS Twenty company read. No CRM writes attempted.")
        if install and not SKILL.exists():
            SKILL.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
            with os.fdopen(os.open(SKILL, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb") as f:
                f.write(data)
        check(SKILL.is_file() and SKILL.read_bytes() == data, "Private skill missing or changed.")
        result = client.rpc("skills/list", cwds=[cwd], forceReload=True)
        matches = [x for row in result["data"] for x in row["skills"] if x["name"] == "altavant-sales"]
        check(len(matches) == 1 and matches[0]["enabled"] and Path(matches[0]["path"]).resolve() == SKILL.resolve(),
              "Check disabled or duplicate altavant-sales skills in this project.")
        print("PASS verified private skill and Codex discovery. Open a fresh chat for newly installed tools.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify only, without setup or login")
    args = parser.parse_args()
    try:
        CLI = binary()
        print("Codex:", CLI, flush=True)
        reuse_names(entries())
        if args.check:
            preflight(entries())
        else:
            configure()
        verify(not args.check)
    except Stop as e:
        sys.exit("Incomplete: " + str(e))
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError, IndexError) as e:
        sys.exit("Incomplete: " + type(e).__name__ + ". Check Codex version, connections and permissions.")
