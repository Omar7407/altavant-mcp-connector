# Connect Codex

For Altavant Sales, use the [one-link setup](../SETUP.md). The steps below connect company knowledge alone. Reuse an existing connection with the same URL.

Use a current Codex desktop app or CLI with remote Streamable HTTP MCP and OAuth support. Check `codex mcp add --help`: it must show `--url`; `codex mcp --help` must show `login`. Older CLIs that lack these cannot follow the command below.

## Codex desktop

1. Open **Settings**, then **MCP servers**.
2. Select **Add server**. Name it **altavant-knowledge**, choose **Streamable HTTP**, and paste:

   ```text
   https://yufdgaslcqtspshcqpxp.supabase.co/functions/v1/altavant-mcp
   ```

3. Save and restart when prompted. Select **Authenticate** for the server.
4. Sign in with your Altavant Microsoft account and complete consent. Use `/mcp` in the composer to inspect the connection.

## Codex CLI

```sh
codex mcp add altavant-knowledge --url https://yufdgaslcqtspshcqpxp.supabase.co/functions/v1/altavant-mcp
codex mcp login altavant-knowledge
codex mcp list
```

No client secret is needed. The authorization server advertises Dynamic Client Registration. In Codex, use `/mcp` to confirm the two tools, then try the [test prompt](../README.md#check-your-connection).

Codex CLI, desktop, and IDE can share MCP configuration. ChatGPT **web** plugins are a separate setup; a local Codex `config.toml` entry does not automatically install a ChatGPT web plugin.

Source: [OpenAI, Model Context Protocol in Codex](https://learn.chatgpt.com/docs/extend/mcp?surface=cli).
