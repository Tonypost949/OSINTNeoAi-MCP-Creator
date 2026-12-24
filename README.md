<div align="center">

# OsintNeoAi MCP Creator

### Any description in. A custom HTTPS MCP endpoint out.

**Subject + action + connection in. Same connection pack out, every time.**
**Copy paste into your AI. No token. No key. No OAuth.**

[![MCP](https://img.shields.io/badge/MCP-Streamable%20HTTP-000000?style=for-the-badge)](https://modelcontextprotocol.io/)
[![Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-1f6feb?style=for-the-badge)](skills/osintneoai-mcp-creator/SKILL.md)
[![Plugin](https://img.shields.io/badge/Plugin-One%20Install-8957e5?style=for-the-badge)](plugin.json)
[![Top 10](https://img.shields.io/badge/Connects%20To-Top%2010%20AI%20Services-2ea043?style=for-the-badge)](#connect--the-top-10)
[![Auth](https://img.shields.io/badge/Auth-None%20Copy%20Paste-f85149?style=for-the-badge)](#connect--the-top-10)
[![Python](https://img.shields.io/badge/Generator-Python%20Stdlib%20Only-3776ab?style=for-the-badge&logo=python&logoColor=white)](skills/osintneoai-mcp-creator/scripts/make_mcp.py)

</div>

---

## What it does

Tell it what you want. It finds what the description needs, fresh.
If a website or repo already has an MCP, it uses that one.
If none exists, it creates one. Anything Google-searchable, reachable
online, or reachable remotely can be made into an MCP.

```text
create me an MCP that [subject] [action] [connection]
```

You get back **only what it takes to connect**: name, HTTPS endpoint,
tools, changeable fields, and the exact paste for the top 10 services.

## Live examples

| MCP | What it does | Endpoint |
|---|---|---|
| **property-deeds-and-contamination** | Contamination + deeds, houses before 1950, whole block. Default: 17631 Cameron Lane, Huntington Beach. 17 tools. | `https://property-deeds-and-contamination.vercel.app/mcp` |
| **foia-request-and-followup** | Anonymous FOIA contact + follow-up. Default: Area 51, 1955-1960. 9 tools. Test run, nothing sent. | `https://foia-request-and-followup.vercel.app/mcp` |

Paste either URL into any service below. That is it.

## Connect — the top 10

| # | Service | Kind | Paste |
|---|---|---|---|
| 1 | ChatGPT | Big AI app | Plugins, +, Add custom MCP server, name + URL, Auth: none |
| 2 | Claude | Big AI app | Customize, Connectors, +, Add custom connector, name + URL |
| 3 | Grok | Big AI app | grok.com/connectors, New Connector, Custom, URL |
| 4 | Cursor | IDE | `{"mcpServers":{"NAME":{"url":"ENDPOINT"}}}` |
| 5 | VS Code | IDE | `{"servers":{"NAME":{"type":"http","url":"ENDPOINT"}}}` |
| 6 | Antigravity | IDE / app | `agy mcp add --type http NAME ENDPOINT` |
| 7 | Claude Code | CLI | `claude mcp add --transport http NAME ENDPOINT` |
| 8 | Codex | CLI | `codex mcp add NAME --url ENDPOINT` |
| 9 | Gemini CLI | CLI | `gemini mcp add --transport http NAME ENDPOINT` |
| 10 | Windsurf | IDE app | `{"mcpServers":{"NAME":{"serverUrl":"ENDPOINT"}}}` |

Outside the top 10? Install one of the 10, connect there first, then
tell that service to add the extra place. It converts from the inside.

## Install the skill

| Service | Install |
|---|---|
| Claude | Customize, Skills, upload this repo as a zip |
| ChatGPT / Grok | Paste `SKILL.md` into Custom GPT / project instructions |
| Cursor | `~/.cursor/skills/osintneoai-mcp-creator/` |
| VS Code | `.github/skills/osintneoai-mcp-creator/` |
| Antigravity | `~/.gemini/config/skills/osintneoai-mcp-creator/` |
| Claude Code | `~/.claude/skills/osintneoai-mcp-creator/` |
| Codex | `~/.codex/skills/osintneoai-mcp-creator/` |
| Gemini CLI | `~/.gemini/skills/osintneoai-mcp-creator/` |
| Windsurf | `~/.codeium/windsurf/skills/osintneoai-mcp-creator/` |

## The rules baked in

| Rule | Plain |
|---|---|
| **Name by function** | Never by the example target. The target is a field value. |
| **Breakdown** | WHEN, WHO, WHERE, WHAT, HOW, WHY. Mentioned fills in, not mentioned stays blank. WHY last, only if the paper states it. |
| **Changeable fields** | Type a new location, year, record type. Same MCP, no rebuild. |
| **Existing first** | Official MCP, then API, then CLI, then data. Create only what is missing. |
| **API keys** | Written in the description line. Nobody is asked to create an account or a key. |
| **No token** | Copy paste into the AI, that is it. |
| **Same pack** | Identical output shape every build. Only the values change. |

## Inside

```text
skills/osintneoai-mcp-creator/
  SKILL.md                 the playbook
  scripts/make_mcp.py      the generator, stdlib only
  scripts/inspect_github.py  any repo in, route verdict out
  references/              connection pack + site registry
plugin.json                the shipping box
INSTALL.md                 install, top 10
```

<div align="center">

**OsintNeoAi** — skill is the playbook, MCP is the hands, plugin is the box.

</div>
