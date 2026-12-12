---
name: mcp-cli
description: Use when another skill needs MCP without registered server schemas.
---

# MCP CLI

Use `scripts/mcp.py` from this skill. The calling skill owns the endpoint, transport, tool choice, and investigation workflow.

```bash
python3 "$HOME/.agents/skills/mcp-cli/scripts/mcp.py" --transport streamable-http --url "https://mcp.example.com/mcp" tools
python3 "$HOME/.agents/skills/mcp-cli/scripts/mcp.py" --transport streamable-http --url "https://mcp.example.com/mcp" describe tool_name
python3 "$HOME/.agents/skills/mcp-cli/scripts/mcp.py" --transport streamable-http --url "https://mcp.example.com/mcp" call tool_name --args '{"key":"value"}'
```

Pass credentials by environment-variable reference, never by value:

```bash
python3 "$HOME/.agents/skills/mcp-cli/scripts/mcp.py" --transport streamable-http --url "https://mcp.example.com/mcp" --header-env "x-api-key=MCP_API_KEY" tools
```

Run with full network access, outside the sandbox. Retry one network or certificate failure outside the sandbox before reporting a blocker.

Use only an endpoint fixed by a trusted calling skill. `tools` returns names only; `describe` loads one schema; `call` exposes one result. The CLI accepts any HTTPS endpoint without credentials, query, or fragment in the URL. The calling skill owns endpoint choice, mutation approval, and safety.

Use `--transport sse` only for legacy MCP endpoints that advertise a session-specific message URL.
