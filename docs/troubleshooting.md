# Connection problems

| What you see | Check |
| --- | --- |
| `MISSING_CREDENTIALS` or HTTP `401` when opening the MCP URL in a browser | Expected for an unsigned web page. Add the URL in an MCP client and complete OAuth. |
| Client cannot find remote HTTP MCP or OAuth commands | Update that client using its official installation instructions. Do not use a local stdio command for this hosted server. |
| Microsoft sign-in works, but knowledge read is denied | Confirm you used your own Altavant Microsoft identity. The MCP checks the server-side identity; a matching email string alone is insufficient. Contact the Altavant MCP operator with the error, without sending a token. |
| Client shows a server but no tools | Finish authentication, restart or refresh the client, then inspect `tools/list`. It should show `search` and `read`. A separate `contribute` tool may also appear. For the Sales Menu, type **/Altavant** alone. If the app intercepts the slash, say “Open the Altavant Sales Menu”. |
| Model answered without searching | Ask it to show the `search` query, returned IDs, and `read` calls. Connection does not force tool use. |
| Model claims a record proves more than it does | Read that record's date, source, scope, limits, and conflicts. Report the specific record ID and claim to the operator. |

Do not post access tokens, Microsoft client secrets, Supabase keys, full customer records, or private conversations in public GitHub issues.
