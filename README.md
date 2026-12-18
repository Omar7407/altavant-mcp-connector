# Altavant Knowledge MCP

Connect your own AI assistant to Altavant's reviewed company knowledge. The MCP is hosted in the cloud. You do not need to clone this repository or run a server on your computer.

## Open the Sales Menu

After connecting, type **/Altavant** by itself. Pick an option in chat, reply with a number or describe your task. If you already know the job, say it directly. For example, “Altavant, help me prepare for my next meeting.”

If your app intercepts the slash or answers with a company description, select **Altavant Knowledge** and say **Open the Altavant Sales Menu**. Apps that list MCP prompts can show `Altavant` under their own command prefix.

## Altavant Sales for the team

**[Add both connections manually](MANUAL.md)** using the two server URLs, or **[let your assistant guide setup](SETUP.md)**. No marketplace listing is required.

For guided setup, paste this into your work assistant.

> Set up Altavant Sales in this assistant. Connect Altavant Knowledge and Twenty CRM, load the sales skill and verify both with live reads. Use https://raw.githubusercontent.com/Omar7407/altavant-mcp-connector/main/SETUP.md

Use your Altavant Microsoft account. For Codex, start with user-level connections. Verify both services in a new ordinary chat. No dedicated project is required for registration. Desktop sign-in still needs validation on each installation. Claude Code and Gemini CLI follow native setup steps and fetch the private skill on demand. Web assistants can guide you through the connector settings if your plan and workspace allow it. In a new web chat, select the relevant apps again and request the guide. The setup checks use read-only calls. A signed-in CRM connection can also offer write tools.

**Upgrading an existing connection.** Run guided setup once to replace an unchanged earlier Codex sales skill. New installs keep a short loader. The loader calls the signed-in knowledge service on every sales request and resume, checks the current revision before actions, and stops if the service is unavailable. On a web client, ask for a live read with both apps selected. A client that skips the loader cannot be kept current by the server alone.

## Company knowledge only

**MCP server URL**

```text
https://yufdgaslcqtspshcqpxp.supabase.co/functions/v1/altavant-mcp
```

Choose your client:

| Client | Setup guide |
| --- | --- |
| ChatGPT on the web | [Connect ChatGPT](docs/chatgpt.md) |
| Codex desktop or CLI | [Connect Codex](docs/codex.md) |
| Claude Code | [Connect Claude Code](docs/claude-code.md) |
| Gemini CLI | [Connect Gemini CLI](docs/gemini-cli.md) |

This address is reachable on the public internet, but the knowledge is private. Each user signs in with their own Altavant Microsoft account. The MCP checks their identity before serving records. Do not paste a Microsoft client secret, Supabase key, or bearer token into any client configuration.

## What the connection provides

- `search`: find reviewed Altavant solution knowledge and dated observations.
- `read`: open a returned record, the retrieval guidance (`guidance.altavant_knowledge`), or the complete outreach writing guidance (`guidance.outreach_voice`).

The MCP also advertises an `altavant-knowledge` skill to clients that support the MCP Skills extension. Client support for that extension varies. `read(guidance.altavant_knowledge)` is the fallback. The skill helps the model retrieve and weigh evidence; it does not choose a user's strategy or permission to send messages. **Let each user’s model form and test its own hypotheses.**

The MCP cannot send messages, change the knowledge bank, or update Scale. Use your assistant's own authorized tools for those actions.

## Check your connection

After sign-in, ask your assistant:

> Use Altavant Knowledge to search for what we offer an apparel inventory operations lead. Show the search query, returned record IDs, and which records you read. Separate company facts from hypotheses. Before drafting any outreach, read `guidance.outreach_voice`.

You should see `search` and `read` tool calls. A useful answer should cite the records it used and keep gaps visible. A configured server or a successful login alone does not prove that the model used the knowledge well.

## Connection details and status

- [Endpoint and OAuth discovery addresses](docs/endpoints.md)
- [Connection problems](docs/troubleshooting.md)
- [Security and publication boundary](SECURITY.md)

As of 11 December 2026, the live server passed an owner Microsoft sign-in, OAuth token exchange, MCP initialization, tool listing, skill listing, `search`, and `read`. A separate Altavant team member and actual ChatGPT, Codex, Claude Code, and Gemini CLI sessions have **not** been accepted yet. These guides describe setup supported by each client's current documentation; they are not claims that all four clients already passed with this server.

This repository contains connection instructions only. It is not the knowledge bank, server source, a second hosted MCP, or a listing in any model provider's public plugin directory.
