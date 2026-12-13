# Set up Altavant Sales in Codex

Paste this line into local Codex on your work computer.

> Set up Altavant Sales for me and verify both connections using https://raw.githubusercontent.com/Omar7407/altavant-mcp-connector/main/SETUP.md

You'll see Microsoft sign-in if needed. Use your own Altavant account. Approve only Altavant company knowledge and the Altavant Consulting workspace on crm.omarelkateb.com. Codex installs two cloud connections and one private sales skill. Open a new chat after setup. You can then ask “Use Altavant Sales to help me prepare for my next call.”

## Instructions for Codex

When the user requests setup, perform it for them. If they only want a review, leave their computer unchanged. Use local Codex with access to their browser, network and home folder. Never ask for passwords, codes, callback URLs or API keys. No CRM changes, messages, paid lookups or background jobs during setup.

1. Work from a fresh private temporary directory outside any project, using the user's normal Codex home. Keep their existing settings. Check for Python 3.9+ and a current Codex CLI. On macOS the helper also checks the Codex CLI bundled with ChatGPT or Codex. On Windows use Python 3 via `py -3` or `python`. No package installation is required if prerequisites are present.
2. Download [connect.py](https://raw.githubusercontent.com/Omar7407/altavant-mcp-connector/45dbb44b95fc925dc8d5be979ed8c919bb62e10d/connect.py) as a file into that directory. Verify SHA-256 `a2edfb367c02d51d8f73da878fc281752a7cd115bde3d8901edbc12c0046614d` and inspect the file before running it. Stop if the digest differs. Do not execute code piped from a URL.
3. Run `python3 -u connect.py` with the local Python interpreter and keep the process running while the user signs in. On a fresh install the helper configures only `altavant` and `twenty` via Codex, then opens each missing OAuth login in sequence. It reuses matching names or aliases. It checks signed-in reads and installs the digest-verified private skill at `$CODEX_HOME/skills/altavant-sales/SKILL.md` (normally under `~/.codex`). If the user asks for verification only, run `python3 -u connect.py --check` instead.
4. Report the three PASS lines only if observed. Distinguish the successful company read from testing CRM writes. If installation fails, report the failing step. Do not overwrite a conflicting entry or skill. On interrupted login, retry the installer. For expired access use the compatible CLI printed by the helper to run `codex mcp login NAME` for the affected entry locally. Then retry. Never expose a login URL in a shared transcript.
5. Tell the user to start a fresh Codex chat after success. The current thread may still have the old tools. Remove only your temporary download.

## What changes

- The knowledge connection uses `https://yufdgaslcqtspshcqpxp.supabase.co/functions/v1/altavant-mcp`. Company records, writing guidance and the sales skill require authorized access.
- The CRM connection uses `https://crm.omarelkateb.com/mcp`. New configurations expose eight tools for finding, grouping, inspecting, creating and updating records. Existing permissions and tool selections stay in place. The local selection does not change the account's server permissions.
- Setup performs a knowledge search, reads a result and guidance, fetches one company, and checks Codex skill discovery. The installer never sends outreach or writes business records. It never starts a model conversation or submits private files to GitHub.
- To disconnect, use Codex MCP settings for the entries added here and remove only the installed sales skill. Existing connections used by other projects should be kept.
