# Connect Gemini CLI

For both services and Altavant Sales, use the [team setup guide](../SETUP.md). This page covers company knowledge alone.

Run this in a terminal with a current Gemini CLI installation:

```sh
gemini mcp add --transport http --scope user altavant-knowledge https://yufdgaslcqtspshcqpxp.supabase.co/functions/v1/altavant-mcp
gemini mcp list
```

Start Gemini CLI. Use `/mcp auth altavant-knowledge` if authentication has not started automatically. Complete the browser's Microsoft sign-in and consent with your own Altavant account. Then use `/mcp` to inspect the connected tools and try the [test prompt](../README.md#check-your-connection).

Gemini CLI documents automatic OAuth discovery and Dynamic Client Registration for remote HTTP MCP servers. Its OAuth flow needs a local browser and loopback callback; headless sessions need another supported login environment. Do not add a bearer token or turn on `--trust` just to make a connection work.

Source: [Google, MCP servers with Gemini CLI](https://geminicli.com/docs/tools/mcp-server/).
