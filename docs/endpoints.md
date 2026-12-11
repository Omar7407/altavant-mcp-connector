# Endpoints

Most people need **only the MCP server URL**. Their client discovers the rest during OAuth. These addresses are here for inspection and troubleshooting, not for pasting credentials or manually calling the token endpoint.

| Purpose | Address |
| --- | --- |
| MCP server, paste this into your client | `https://yufdgaslcqtspshcqpxp.supabase.co/functions/v1/altavant-mcp` |
| Protected-resource metadata | `https://yufdgaslcqtspshcqpxp.supabase.co/functions/v1/altavant-mcp/oauth-protected-resource` |
| OAuth server metadata | `https://yufdgaslcqtspshcqpxp.supabase.co/auth/v1/.well-known/oauth-authorization-server` |
| OAuth issuer | `https://yufdgaslcqtspshcqpxp.supabase.co/auth/v1` |
| Authorization | `https://yufdgaslcqtspshcqpxp.supabase.co/auth/v1/oauth/authorize` |
| Token exchange | `https://yufdgaslcqtspshcqpxp.supabase.co/auth/v1/oauth/token` |
| Dynamic client registration | `https://yufdgaslcqtspshcqpxp.supabase.co/auth/v1/oauth/clients/register` |

The sign-in and consent page is hosted separately at `https://altavant-mcp-auth.omarelkateb07.workers.dev/oauth/consent`. The authorization server sends a client there during login. Opening this page directly is not the way to connect an assistant.

The MCP server returns HTTP `401` without a user token and advertises the protected-resource metadata in `WWW-Authenticate`. This is expected. A browser tab showing `MISSING_CREDENTIALS` does not mean the service is down. A signed-in MCP client sends a bearer token and can call `initialize`, `tools/list`, `tools/call`, and supported skill methods.

These URLs were read from the live server's challenge and OAuth metadata on 11 December 2026. The [Supabase dashboard page](https://supabase.com/dashboard/project/yufdgaslcqtspshcqpxp/functions/altavant-mcp) is for operators to view the deployment; it is not an MCP connection address.
