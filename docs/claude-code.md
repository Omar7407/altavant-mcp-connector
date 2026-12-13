# Connect Claude Code

For both services and Altavant Sales, use the [team setup guide](../SETUP.md). This page covers company knowledge alone.

Run this in a terminal with a current Claude Code installation:

```sh
claude mcp add --transport http --scope user altavant-knowledge https://yufdgaslcqtspshcqpxp.supabase.co/functions/v1/altavant-mcp
claude mcp login altavant-knowledge
claude mcp get altavant-knowledge
```

`--scope user` makes this connection available to your Claude Code sessions. The login command opens a browser. Sign in with your own Altavant Microsoft account and complete consent. No client ID, client secret, or pasted token is required for the server's advertised Dynamic Client Registration.

Inside Claude Code, `/mcp` shows connection status and tools. Confirm `search` and `read`, then try the [test prompt](../README.md#check-your-connection). If the terminal cannot open a browser, `claude mcp login altavant-knowledge --no-browser` prints a URL and asks you to paste the final redirect URL back into the terminal.

Source: [Anthropic, Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp).
