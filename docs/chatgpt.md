# Connect ChatGPT

For both services and Altavant Sales, use the [team setup guide](../SETUP.md). This page covers company knowledge alone.

Use ChatGPT on the web. Workspace policy or your plan may restrict adding custom MCP plugins.

1. Open [ChatGPT Plugins](https://chatgpt.com/plugins) and sign in to your own ChatGPT account.
2. Select **+**, then **Add custom MCP server**.
3. Name it **Altavant Knowledge**. For the server URL, paste:

   ```text
   https://yufdgaslcqtspshcqpxp.supabase.co/functions/v1/altavant-mcp
   ```

4. Choose **OAuth** authentication. This server advertises Dynamic Client Registration, so do not enter a Microsoft app client ID, client secret, Supabase key, or bearer token. If the form offers a client registration choice, use automatic discovery or Dynamic Client Registration.
5. Review ChatGPT's risk notice, create the custom plugin, and install it in your personal plugins or allowed workspace.
6. Open a chat, type `@`, select **Altavant Knowledge**, and ask it to search. Complete the Microsoft sign-in and consent flow if prompted.
7. Confirm the plugin exposes `search` and `read`. A separate `contribute` tool may also appear. For the Sales Menu, type **/Altavant** alone. If the app intercepts the slash, say “Open the Altavant Sales Menu”. Try the [test prompt](../README.md#check-your-connection).

The [Supabase Edge Function dashboard](https://supabase.com/dashboard/project/yufdgaslcqtspshcqpxp/functions/altavant-mcp) is an operator view, **not** the URL to paste into ChatGPT. The `/oauth/consent` page is opened by the OAuth flow; it is not the MCP server URL.

ChatGPT plugin creation and Altavant sign-in may be separate steps. A plugin appearing in your list does not prove that sign-in or a knowledge read succeeded. If tool metadata changes later, use **Refresh** on its plugin detail page and test in a new chat.

Source: [OpenAI, Add custom MCP server](https://developers.openai.com/api/docs/guides/custom-mcp-server) and [Connect and test your plugin](https://developers.openai.com/plugins/deploy/connect-chatgpt).
