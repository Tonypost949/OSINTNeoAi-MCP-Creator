#!/usr/bin/env python3
"""Inspect any GitHub repo and decide how to make an MCP out of it.

Usage: inspect_github.py <github-url-or-owner/repo> [--tools-out tools.json]

Verdict routes, in order:
  use_existing_mcp  repo already ships an MCP server, reuse it
  wrap_api          repo documents an API or OpenAPI spec, wrap that
  wrap_cli          repo ships a CLI, run it local or remote behind MCP
  wrap_repo_data    repo is data or docs, expose search and read tools
Stdlib only, public GitHub API, no token needed for public repos.
"""
import argparse
import json
import re
import sys
import urllib.request

API = "https://api.github.com"


def get(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "osintneoai-mcp-creator/1.0",
        "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8", "replace"))


def parse_repo(text):
    text = text.strip().rstrip("/")
    m = re.search(r"github\.com[/:]([^/]+)/([^/#?]+)", text)
    if m:
        return m.group(1), m.group(2).removesuffix(".git")
    m = re.fullmatch(r"([^/\s]+)/([^/\s]+)", text)
    if m:
        return m.group(1), m.group(2).removesuffix(".git")
    raise SystemExit("not a GitHub repo: " + text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--tools-out", default="")
    args = ap.parse_args()
    owner, name = parse_repo(args.repo)
    full = owner + "/" + name

    info = get(API + "/repos/" + full)
    branch = info.get("default_branch", "main")
    tree = get(API + "/repos/" + full + "/git/trees/" + branch + "?recursive=1")
    paths = [t["path"] for t in tree.get("tree", []) if t.get("type") == "blob"]

    def find(pattern):
        rx = re.compile(pattern, re.I)
        return [p for p in paths if rx.search(p)][:20]

    mcp_paths = find(r"(^|/)(mcp|server\.json$|\.mcp\.json$|mcp[_-]?server)")
    openapi_paths = find(r"(openapi|swagger)\.(ya?ml|json)$")
    manifests = find(r"(^|/)(package\.json|pyproject\.toml|Cargo\.toml|go\.mod|requirements\.txt|setup\.py)$")
    cli_hints = find(r"(^|/)(cli|__main__|main)\.(py|js|ts|go|rs)$|(^|/)bin/")
    readme = next((p for p in paths if re.fullmatch(r"readme(\..+)?", p, re.I)), "")

    if mcp_paths:
        route = "use_existing_mcp"
        why = "repo already ships MCP paths, vet and reuse before building"
    elif openapi_paths:
        route = "wrap_api"
        why = "OpenAPI spec in repo, generate tools from its operations"
    elif cli_hints or manifests:
        route = "wrap_cli"
        why = "repo ships code or a CLI, vet it, install isolated, run local or remote behind MCP tools"
    else:
        route = "wrap_repo_data"
        why = "repo is data or docs, expose search, tree, file, and readme tools"

    verdict = {
        "repo": full,
        "url": info.get("html_url"),
        "description": info.get("description"),
        "language": info.get("language"),
        "license": (info.get("license") or {}).get("spdx_id"),
        "stars": info.get("stargazers_count"),
        "updated_at": info.get("pushed_at"),
        "default_branch": branch,
        "files": len(paths),
        "tree_truncated": bool(tree.get("truncated")),
        "readme": readme,
        "mcp_paths": mcp_paths,
        "openapi_paths": openapi_paths,
        "manifests": manifests,
        "cli_hints": cli_hints,
        "route": route,
        "why": why,
    }
    print(json.dumps(verdict, indent=2))

    if args.tools_out:
        raw = "https://raw.githubusercontent.com/" + full + "/" + branch
        tools = [
            {"name": "repo_info", "description": "Metadata for " + full + ": description, language, license, stars, last push.",
             "inputSchema": {"type": "object", "properties": {}},
             "handler": {"type": "http_get", "url_template": API + "/repos/" + full}},
            {"name": "repo_readme", "description": "Read the README of " + full + ".",
             "inputSchema": {"type": "object", "properties": {}},
             "handler": {"type": "http_get", "url_template": raw + "/" + (readme or "README.md")}},
            {"name": "repo_tree", "description": "List every file path in " + full + ".",
             "inputSchema": {"type": "object", "properties": {}},
             "handler": {"type": "http_get", "url_template": API + "/repos/" + full + "/git/trees/" + branch + "?recursive=1"}},
            {"name": "repo_file", "description": "Read one file from " + full + " by repo path.",
             "inputSchema": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]},
             "handler": {"type": "fetch_url", "allowed_host": "raw.githubusercontent.com"}},
            {"name": "repo_search_code", "description": "Search public code for a string, scoped by the query you pass.",
             "inputSchema": {"type": "object", "properties": {"q": {"type": "string"}}, "required": ["q"]},
             "handler": {"type": "http_get", "url_template": "https://sourcegraph.com/.api/search/stream?q=context:global+repo:%5Egithub%5C.com/" + full + "%24+{q}&v=V3&t=literal"}},
            {"name": "repo_releases", "description": "List releases of " + full + ".",
             "inputSchema": {"type": "object", "properties": {}},
             "handler": {"type": "http_get", "url_template": API + "/repos/" + full + "/releases?per_page=20"}},
            {"name": "repo_issues", "description": "List open issues and pull requests in " + full + ".",
             "inputSchema": {"type": "object", "properties": {}},
             "handler": {"type": "http_get", "url_template": API + "/repos/" + full + "/issues?per_page=20&state=open"}},
        ]
        with open(args.tools_out, "w", encoding="utf-8") as fh:
            json.dump(tools, fh, indent=1)
        print("tools written:", args.tools_out, len(tools), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
