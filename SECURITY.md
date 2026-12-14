# Security and scope

This public guide covers a private read-only knowledge service and a separate CRM with read and write permissions. It contains no company knowledge bank, customer transcript, token, Microsoft app secret, Supabase service key, or private test response.

The knowledge server is reachable from the internet. It requires a user token, checks Altavant identity server-side, and exposes only `search` and `read`. Each teammate uses their own Microsoft sign-in. A shared URL is not shared access.

The model and its host receive knowledge returned by the MCP. Each user should use a client and account they are authorized to use for company work. This repository does not grant outreach, sending, publishing, or Scale writeback authority.

This repository is not an OpenAI, Anthropic, or Google marketplace listing. Client-specific setup and actual access still depend on the client and its workspace policy.

If you find a security problem, contact the repository owner privately. Do not include credentials or private knowledge in a public issue.

## Codex team setup

The setup guide pins the helper by commit and digest. The helper pins the small loader. It checks the digest of the authenticated guide and rechecks the revision with the same trusted server. No remote policy is installed or executed as code. This consistency check depends on the signed-in service and does not grant permission to act. Codex manages OAuth. The CRM uses its own workspace permissions. Tool selection in Codex narrows the default interface but cannot restrict other clients. Never attach local Codex configuration, OAuth output or customer data to a support issue.

Claude Code and Gemini CLI use a small local skill that reads the signed-in team guide. Other clients may expose more CRM actions than the eight selected for new Codex connections. Review workspace and client permissions before use.

The normal setup uses user-level connections. The legacy optional `--prepare-project` flag can create a dedicated sales folder. Its project configuration requires live connections at startup, so an outage can block that project. The helper never grants project trust. It inspects the local Codex prompt preview in memory for tool names and skill presence. It neither prints nor saves the preview. Verify both reads again in your desktop chat.
