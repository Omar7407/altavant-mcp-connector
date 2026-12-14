# Connect Altavant manually

Use this route to connect from your assistant's settings. No public listing, clone or dedicated sales folder is needed. Prefer help from your assistant? Choose [guided setup](SETUP.md) instead. Pick one route and reuse any existing connections.

## 1. Add two connections

**Altavant Knowledge** gives you company research and the private sales guide.

```text
https://yufdgaslcqtspshcqpxp.supabase.co/functions/v1/altavant-mcp
```

**Twenty CRM** gives you access to customer records in the [Altavant Consulting workspace](https://crm.omarelkateb.com/).

```text
https://crm.omarelkateb.com/mcp
```

Use **Streamable HTTP** and **OAuth** for each. Choose **Automatic registration (DCR)** if asked. Leave static client IDs, secrets, tokens and headers blank. Sign in through your own Altavant Microsoft account. Check the workspace and requested permissions before accepting. Never send anyone your login link, password or code.

## 2. Use your assistant's settings

### ChatGPT

After connection, [check an untagged request and set up the optional sales shortcut](SETUP.md#chatgpt-web). Knowledge retrieval and loading the sales guide are separate checks. Browser access depends on the current mode and account.


1. Open [Plugins](https://chatgpt.com/plugins). Select **+**, then **Add custom MCP server**.
2. Enter **Altavant Knowledge** and its server URL from step 1. Choose OAuth. Review the notice and select **Create as a plugin**. Install it.
3. Repeat for **Twenty CRM**, using its own URL. In a new chat, type `@` and select both plugins. Complete each sign-in.
4. If creation is missing, ask the workspace owner to check [custom plugin access](https://help.openai.com/en/articles/12584461). If the owner already added them, install those copies.

[OpenAI instructions](https://developers.openai.com/api/docs/guides/custom-mcp-server)

### Codex desktop

1. Open **Settings**, then **MCP servers**. Reuse a server with a matching URL. Otherwise choose **Add server** and **Streamable HTTP**.
2. Enter `altavant` and the Knowledge URL. Save and authenticate. Repeat with `twenty` and the CRM URL.
3. Use the sign-in action in the desktop app if it says either server is signed out. A successful terminal check alone cannot verify desktop access. Start a new ordinary chat and run step 3 below.

[Codex instructions](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

### Claude web and desktop

Open **Settings**, **Connectors**, **+ Add**, **Add custom connector**. Paste one URL at a time, choose **Continue**, confirm OAuth and automatic registration, then connect. On Team or Enterprise, an owner adds the connectors first. Each seller then connects their account. Check that both are enabled in the conversation.

[Claude instructions](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)

### Gemini web

Google currently limits this route to eligible US adults using personal Google accounts with History on. Work and school accounts are excluded. Use only an account approved for company data. If ineligible, skip this route.

On [Gemini web](https://gemini.google.com/), open **Settings**, **Connected Apps**, **Custom apps**. Add one URL at a time, select **Next** and follow the prompts. Select the connected apps with `@` when needed.

[Google eligibility and instructions](https://support.google.com/gemini/answer/17209137)

### Claude Code and Gemini CLI

Use the [Claude Code](SETUP.md#claude-code) or [Gemini CLI](SETUP.md#gemini-cli) commands in the setup guide. They register both endpoints in your user settings. Gemini CLI may disable connections in untrusted locations.

## 3. Test before outreach

Paste this in a new conversation with both connections selected.

> Make a fresh Altavant Knowledge read of guidance.altavant_sales. Read its freshness_check as section_id. Confirm status current with the same digest and revision. Pause if the check fails. Search for apparel inventory counting and open one result. Use Twenty CRM to read one company ID without displaying it. Tell me the tools called, the knowledge record ID, whether the company read succeeded and whether create and update are available. Do not send, invite, enrich or change any records.

A successful read test should show a knowledge search, a record read and a CRM lookup. An empty CRM response needs a workspace or visibility check. Listed write tools do not establish write permission. Keep the first test read-only. Before real outreach, confirm the team's previous messages and opt-outs are available. A list of people alone cannot establish contact history.

**Before live outreach, [check the channels in this chat](https://github.com/Omar7407/altavant-mcp-connector/blob/main/SETUP.md#check-the-channels-in-this-chat).** A working CRM login alone says nothing about the ability to read or send email.

## 4. Try an ordinary sales request

> For Altavant, draft an opener for an apparel operations manager. Use our company evidence and check our team's contact history before suggesting a new contact. Do not send or save anything.

Check the tool activity. If either service is missing, select both again and retry the connection test. If the assistant used a different source, pause outreach and report the missing connection. Never assume a person is new when history is unavailable.

**Manual connection and skill installation are separate.** Load the guide again on every sales request and resume. In a client without a persistent loader, explicitly request a new read of `guidance.altavant_sales`. A saved guide cannot establish freshness. Use [guided setup](SETUP.md) for a local skill where supported. LinkedIn, email, WhatsApp and browser access are separate from both connections.
