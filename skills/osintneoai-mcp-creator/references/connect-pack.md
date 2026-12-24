# Connection pack reference

The end result of every MCP Creator run. Fill in NAME and URL, delete the
clients the user does not use, and hand back only this. Never put a token
value in this file. Say where the token lives instead.

Checked against vendor docs and current guides, 2026-12-24. Remote servers
speak Streamable HTTP at one HTTPS URL ending in /mcp. Claude and ChatGPT
connect from their own cloud, so the URL must be public on port 443.
ChatGPT cannot send a fixed API key, so a ChatGPT facing server needs
OAuth or no auth. Claude, Claude Code, Codex, Cursor, VS Code, and
Antigravity can send a bearer header.

## ChatGPT (web)

Settings, Security and login, turn on Developer mode. Then Plugins, plus,
Add custom MCP server. Name it NAME, paste URL, pick OAuth, confirm,
Create as a plugin, install it, then call it with @NAME in a chat.

## Claude (web, desktop, phone)

Customize, Connectors, plus, Add custom connector. Name it NAME, paste
URL, add it, then connect and approve the sign in.

## Claude Code

```bash
claude mcp add --transport http NAME URL
```

With a bearer token, add the header flag with the token from secure
storage, then run /mcp inside Claude Code to check it.

## Codex

```bash
codex mcp add NAME --url URL
```

Or add it under Settings, MCP servers, in the desktop app.

## Cursor

Add to ~/.cursor/mcp.json, or .cursor/mcp.json for one project:

```json
{
  "mcpServers": {
    "NAME": { "url": "URL" }
  }
}
```

## VS Code

Add to .vscode/mcp.json in the workspace, or the user mcp.json:

```json
{
  "servers": {
    "NAME": { "type": "http", "url": "URL" }
  }
}
```

## Gemini CLI and Antigravity

```bash
gemini mcp add --transport http NAME URL
```

Antigravity reads mcp_config.json with the URL in a serverUrl field:

```json
{
  "mcpServers": {
    "NAME": { "serverUrl": "URL" }
  }
}
```

## Plugin box (installable bundle)

When the user wants one install instead of pasting a URL per client, ship
the generated plugin folder. It carries both spellings so Agent Plugins
and Claude Code both read it:

```text
NAME-plugin/
  plugin.json
  .claude-plugin/plugin.json
  mcp.json
  .mcp.json
  skills/NAME/SKILL.md
```

The skill inside teaches the workflow. The mcp config points at URL.
That is the whole difference. Skill is the playbook, MCP is the hands,
plugin is the box that ships both.
