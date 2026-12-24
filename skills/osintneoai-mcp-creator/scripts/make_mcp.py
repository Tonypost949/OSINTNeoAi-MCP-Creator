#!/usr/bin/env python3
"""OsintNeoAi MCP Creator generator.

Turns a description (plus an optional website or GitHub URL and an
optional tools file) into a stateless Streamable HTTP MCP server, an
optional plugin box, and a CONNECT.md holding only what is needed to
connect the endpoint to the most popular AI clients.

Stdlib only. The generated server is stdlib only too.
"""
import argparse
import json
import os
import re
import sys
from urllib.parse import urlparse

SERVER_TEMPLATE = '''#!/usr/bin/env python3
"""__NAME__ MCP server. Stateless Streamable HTTP at POST /mcp.
Auth: none. Copy paste the endpoint, that is it.
Auth: none. No token, no OAuth, no header, unless the user asks for a lock.
"""
import json
import os
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

NAME = "__NAME__"
DESCRIPTION = __DESCRIPTION__
SOURCE_URL = "__SOURCE_URL__"
TOOLS = __TOOLS__


def tool_result(text, is_error=False):
    return {"content": [{"type": "text", "text": text}], "isError": is_error}


def http_get(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": NAME + "-mcp/1.0", **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = resp.read(200000)
    return body.decode("utf-8", "replace")


def run_tool(tool, args):
    handler = tool.get("handler", {})
    kind = handler.get("type", "static")
    if kind == "static":
        return handler.get("text", DESCRIPTION)
    if kind == "card":
        # Interchangeable target card. The noun is the target, the tags are
        # its modifiers: location, year, record type, asset or paperwork
        # type. Swap any tag and the same card routes to the same sources.
        tags = dict(handler.get("defaults", {}))
        tags.update({k: v for k, v in args.items() if v not in ("", None)})
        text = handler.get("text_template", "")
        for key, value in tags.items():
            text = text.replace("{" + key + "}", str(value))
        return text
    if kind == "http_get":
        url = handler["url_template"]
        for key, value in args.items():
            url = url.replace("{" + key + "}", urllib.parse.quote(str(value), safe=""))
        if "{" in url:
            raise ValueError("missing argument for " + url)
        return http_get(url, handler.get("headers"))
    if kind == "fetch_url":
        url = str(args.get("url", ""))
        parsed = urlparse(url)
        if parsed.scheme != "https":
            raise ValueError("only https URLs are allowed")
        allowed = handler.get("allowed_host", "")
        if allowed and parsed.hostname != allowed:
            raise ValueError("host locked to " + allowed)
        return http_get(url)
    raise ValueError("unknown handler type " + kind)


def handle_rpc(msg):
    method = msg.get("method", "")
    mid = msg.get("id")
    params = msg.get("params") or {}
    if method == "initialize":
        result = {
            "protocolVersion": params.get("protocolVersion", "2025-03-26"),
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": NAME, "version": "1.0.0"},
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": [
            {"name": t["name"], "description": t["description"],
             "inputSchema": t.get("inputSchema", {"type": "object", "properties": {}})}
            for t in TOOLS]}
    elif method == "tools/call":
        name = params.get("name", "")
        args = params.get("arguments") or {}
        tool = next((t for t in TOOLS if t["name"] == name), None)
        if tool is None:
            return {"jsonrpc": "2.0", "id": mid,
                    "error": {"code": -32602, "message": "unknown tool " + name}}
        try:
            result = tool_result(run_tool(tool, args))
        except Exception as exc:
            result = tool_result(str(exc), is_error=True)
    elif method.startswith("notifications/"):
        return None
    else:
        return {"jsonrpc": "2.0", "id": mid,
                "error": {"code": -32601, "message": "method not found " + method}}
    return {"jsonrpc": "2.0", "id": mid, "result": result}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send_json(self, code, payload):
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path in ("/", "/health"):
            self.send_json(200, {"name": NAME, "description": DESCRIPTION,
                                 "source": SOURCE_URL, "tools": len(TOOLS),
                                 "mcp": "/mcp"})
        else:
            self.send_json(405, {"error": "POST JSON-RPC to /mcp"})

    def do_POST(self):
        if urlparse(self.path).path not in ("/mcp", "/api/mcp"):
            self.send_json(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length", "0"))
        try:
            msg = json.loads(self.rfile.read(length) or b"{}")
        except Exception:
            self.send_json(400, {"jsonrpc": "2.0", "id": None,
                                 "error": {"code": -32700, "message": "parse error"}})
            return
        reply = handle_rpc(msg)
        if reply is None:
            self.send_response(202)
            self.send_header("Content-Length", "0")
            self.end_headers()
        else:
            self.send_json(200, reply)


# Serverless python hosts look for a handler class; plain hosts use __main__.
handler = Handler

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(NAME + " MCP on http://127.0.0.1:" + str(port) + "/mcp")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
'''

CONNECT_TEMPLATE = """# Connect {name}

{name} MCP. {description}
Tools: {tool_names}
Endpoint: {endpoint}
Auth: {auth}
API keys: {api_keys}

Understanding, same breakdown every time. Mentioned fills in, not
mentioned stays blank:
WHEN: {when}
WHO: {who}
WHERE: {where}
WHAT: {what}
HOW: {how}
WHY: {why}

Fields you can change. Type a new value for any of them, the same MCP reuses itself, no rebuild:
{fields}
Want any field changed? Say the field and the new value.

That is all you need. Link it up, top 10 services plus Muse and OpenCode, exact paste for each.
Copy paste, that is it. No token, no key, no OAuth, no header.

## 1. ChatGPT (big AI app)
Settings, Security and login, Developer mode on. Plugins, plus, Add
custom MCP server. Name: {name}. URL: {endpoint}. Auth: none.
Then install it and call it with @{name}.

## 2. Claude (big AI app)
Customize, Connectors, plus, Add custom connector. Name: {name}.
URL: {endpoint}. Add, connect. No auth.

## 3. Grok (big AI app)
grok.com/connectors, New Connector, Custom. URL: {endpoint}.
No auth.

## 4. Cursor (IDE)
Settings, MCP, Add new MCP server, or ~/.cursor/mcp.json:
{{"mcpServers": {{"{name}": {{"url": "{endpoint}"}}}}}}

## 5. VS Code / Copilot (IDE)
.vscode/mcp.json:
{{"servers": {{"{name}": {{"type": "http", "url": "{endpoint}"}}}}}}
Then start the server from the file and pick its tools in Copilot Chat agent mode.

## 6. Antigravity (IDE and app)
~/.gemini/config/mcp_config.json:
{{"mcpServers": {{"{name}": {{"serverUrl": "{endpoint}"}}}}}}
Or one line: agy mcp add --type http {name} {endpoint}

## 7. Claude Code (CLI)
claude mcp add --transport http {name} {endpoint}

## 8. Codex (CLI)
codex mcp add {name} --url {endpoint}

## 9. Gemini CLI (CLI)
gemini mcp add --transport http {name} {endpoint}

## 10. Windsurf (IDE app)
~/.codeium/windsurf/mcp_config.json:
{{"mcpServers": {{"{name}": {{"serverUrl": "{endpoint}"}}}}}}
Then refresh MCP servers in Cascade settings.

## 11. Muse (big AI app)
Add a custom connector / MCP server in Muse with the name and
this URL: {endpoint}. Auth: none.

## 12. OpenCode (CLI / IDE)
In opencode.json under "mcp":
{{"{name}": {{"type": "remote", "url": "{endpoint}", "enabled": true}}}}
No auth, no key.

## Convert to anything else
Same pack every time, only the values change. This endpoint describes
itself, tools/list is its menu, so opening it in any service above shows
exactly what it does. A service not on the list: point it at the same
URL with the same auth, no rebuild. Local stdio only client: bridge it,
npx -y mcp-remote {endpoint}.
REST only client: thin gateway over the same tools. Want your own custom
stuff added, a source, a tool, a field: say it in the description line.
Need a place outside this list: install at least one of the services above, connect
this MCP there first, then tell that service to add the extra place. It
can see the endpoint, tools and fields, so it converts from the inside.

environment. It is never written in this file. Auth stays none
unless the user explicitly asks for a lock.

Run it local, online, or remote. Local is python3 server.py on your
machine. Online is this same server deployed at the HTTPS endpoint,
on any public HTTPS host at all (own machine, VPS, Docker, any open
source runtime). No vendor, no account, no key required by design.
Remote is this server on your machine reached through a secure tunnel
or private network name. Search switches are yes or no per place:
public sites, Google web, GitHub, and code search default yes. Local
machine, Google Drive and clouds, and email and docs follow your
saved yes or no. A switch that is off is never searched.
"""


def slugify(text):
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "custom-mcp"


def default_tools(name, description, source_url):
    tools = [{
        "name": "describe",
        "description": "Say what this MCP is and where it came from.",
        "inputSchema": {"type": "object", "properties": {}},
        "handler": {"type": "static",
                    "text": name + ": " + description + " Source: " + (source_url or "description only")},
    }]
    if source_url:
        host = urlparse(source_url).hostname or ""
        tools.append({
            "name": "fetch_source_page",
            "description": "Fetch a public https page from " + host + " and return its text.",
            "inputSchema": {"type": "object",
                            "properties": {"url": {"type": "string"}},
                            "required": ["url"]},
            "handler": {"type": "fetch_url", "allowed_host": host},
        })
    return tools


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
    print("wrote", path)


def main():
    ap = argparse.ArgumentParser(description="Create a custom HTTPS MCP from a description.")
    ap.add_argument("--name", required=True)
    ap.add_argument("--description", required=True)
    ap.add_argument("--source-url", default="")
    ap.add_argument("--tools", default="", help="JSON file: list of tool objects")
    ap.add_argument("--out", required=True)
    ap.add_argument("--endpoint", default="", help="live https /mcp URL once deployed")
    ap.add_argument("--auth", default="none")
    ap.add_argument("--plugin", action="store_true", help="also build the plugin box")
    ap.add_argument("--field", action="append", default=[],
                    help="repeatable changeable field line, e.g. "
                         "'location = 17631 Cameron Lane block (type another street, address, block, APN, or city)'")
    for slot in ("when", "who", "where", "what", "how", "why"):
        ap.add_argument("--" + slot, default="")
    ap.add_argument("--api-key-for", action="append", default=[],
                    help="repeatable: 'Service (required|optional|none, note)'. "
                         "Reported in the connection pack only. Never creates "
                         "an account or key, never asks anyone to add one.")
    args = ap.parse_args()

    name = slugify(args.name)
    if args.tools:
        with open(args.tools, encoding="utf-8") as fh:
            tools = json.load(fh)
    else:
        tools = default_tools(name, args.description, args.source_url)
    for tool in tools:
        tool["name"] = slugify(tool["name"]).replace("-", "_")

    server = (SERVER_TEMPLATE
              .replace("__NAME__", name)
              .replace("__DESCRIPTION__", json.dumps(args.description))
              .replace("__SOURCE_URL__", args.source_url)
              .replace("__TOOLS__", json.dumps(tools, indent=2)))
    # server.py uses urlparse from urllib.parse
    server = server.replace("import urllib.parse\n", "import urllib.parse\nfrom urllib.parse import urlparse\n")

    out = os.path.abspath(args.out)
    write(os.path.join(out, "server.py"), server)
    write(os.path.join(out, "api", "mcp.py"), server)
    write(os.path.join(out, "tools.json"), json.dumps(tools, indent=2) + "\n")
    # No vendor host config is generated. server.py + Dockerfile run on any
    # public HTTPS host; a host-specific rewrite (e.g. /mcp -> /api/mcp) is
    # that host's one-line config at deploy time, never baked into the MCP.
    write(os.path.join(out, "Dockerfile"),
          "FROM python:3.12-slim\nWORKDIR /app\nCOPY server.py .\n"
          "ENV PORT=8000\nEXPOSE 8000\nCMD [\"python3\", \"server.py\"]\n")

    endpoint = args.endpoint or ("https://" + name + ".example.com/mcp  (placeholder, replace after deploy)")
    connect = CONNECT_TEMPLATE.format(
        name=name, description=args.description, endpoint=endpoint,
        auth=args.auth,
        api_keys="; ".join(args.api_key_for) if args.api_key_for else "none needed",
        when=args.when, who=args.who, where=args.where, what=args.what, how=args.how, why=args.why,
        fields="\n".join("- " + f for f in args.field) if args.field else "- none, this MCP has no changeable fields", tool_names=", ".join(t["name"] for t in tools))
    write(os.path.join(out, "CONNECT.md"), connect)

    if args.plugin:
        plug = os.path.join(out, "plugin")
        manifest = {"name": name, "version": "1.0.0", "description": args.description}
        write(os.path.join(plug, "plugin.json"), json.dumps(manifest, indent=2) + "\n")
        write(os.path.join(plug, ".claude-plugin", "plugin.json"),
              json.dumps(manifest, indent=2) + "\n")
        mcp_cfg = {"mcpServers": {name: {"type": "http", "url": endpoint.split(" ")[0]}}}
        write(os.path.join(plug, "mcp.json"), json.dumps(mcp_cfg, indent=2) + "\n")
        write(os.path.join(plug, ".mcp.json"), json.dumps(mcp_cfg, indent=2) + "\n")
        write(os.path.join(plug, "skills", name, "SKILL.md"),
              "---\nname: " + name + "\ndescription: " + args.description + "\n---\n\n"
              "# " + name + "\n\nUse the " + name + " MCP tools for this work. "
              "The MCP is the hands, this skill is the playbook, the plugin is the box.\n")

    print(json.dumps({"name": name, "out": out, "tools": [t["name"] for t in tools],
                      "endpoint": endpoint}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
