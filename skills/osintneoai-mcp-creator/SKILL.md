---
name: osintneoai-mcp-creator
description: Turn any description, website, or GitHub URL into a custom HTTPS MCP endpoint, reusing an official MCP when one exists and creating one when none does, then hand back only the connection pack for the top 10 AI services. Subject plus action plus connection in, same pack out, copy paste, no token.
---

# OsintNeoAi MCP Creator

## Know which layer you are making

- Treat a skill as the playbook. It is markdown instructions that teach an AI how to do a task right.
- Treat an MCP server as the hands. It is a live service that gives an AI tools it does not have on its own.
- Treat a plugin as the shipping box. It bundles one or more skills plus the MCP connection config so one install gives both.
- Treat OsintNeoAi itself as the product and brand. Its MCP is the bundled live endpoint, its skill is the playbook for using that endpoint right, and its plugin is the installable box holding both.
- Use this skill as the factory. It turns any description, website, or GitHub URL into a custom HTTPS MCP endpoint, then hands back only the connection pack.

## Take the description in

- Accept a plain description, a website URL, a GitHub URL, or all three together.
- Every ask is the same three parts, no matter what they ask for. A subject, what it is about. An action, what it does. A connection, where it connects, a website, a repo, a service, or the top 10 by default. Subject plus action plus connection in, same output on the same 10 services out, every time.
- Name the MCP from the description in lowercase hyphen form and keep that name identical in the server, the plugin, and the connection pack.
- Name it by what it does, never by the example target. A deeds and contamination MCP for one address is property-deeds-and-contamination, not the address name, because the location is a tag that swaps. The example target lives in the defaults, not the name.
- Write down the exact tools the description needs before building anything. A tool the description does not need does not get built.
- Find the sources the description needs, fresh each build, from public live sources anyone can reach: the named systems' own public sites and developer docs, and GitHub. No particular list is the starting point, and no saved registry bounds the search.
- HARD RULE, no exceptions: everything public, or it does not go in. Never go hunting around the local disk for a master list, registry file, or saved site list. Those are one machine's private working files, not accessible to everyone, and looking for them wastes the whole build. If the Creator wants to pull from a list, that list must live on GitHub in a public repo where anyone can get it. The references/site-registry.md in this skill is historical counts only. If a source is not public and reachable by anyone, it does not go in the MCP.
- Ask one short question only when a missing choice changes the tools, the data, or who may connect. Otherwise build.

## Build on interchangeable tags, not hard coded targets

- Split every description into a target noun plus its modifiers. The modifiers are the meta tags, also called attributes or facets.
- Use the same tag set every time. Location, year or year range, record type, and asset or paperwork type cover most descriptions. Add a tag only when the description truly needs a new factor.
- Treat location as a tag, never as baked in text. An address, a block, an APN, a city, or coordinates all fill the same location tag.
- Treat year as a tag. Before 1950, a single year, or a range all fill the same year tag and drive the date filters on every source.
- Treat record type as a tag. Contamination, deeds, census, newspapers, permits, wells, and court paper are values of one tag, and each value routes to its own source cards.
- Make each source an interchangeable card. A card takes the tags, knows which record types it answers, and returns paper or a named gap.
- Ship a target card tool in every MCP built this way. It takes the tags, fills defaults from the original description, and returns the routing plan, so changing the address, the year, or the record type reuses the whole MCP with no rebuild.
- Prove the swap before calling it done. Run the target card once with the original tags and once with a different location, year, and record type, and show both plans routing correctly.
- Spit back the changeable fields with the pack, every time. Basic directions, plain words: each field name, its current value, and what to type to change it. Location: type another street, address, block, APN, or city. Year: type another year or range. Record type and asset type the same way.
- End by asking if they want any field changed. One plain question. Changing a field reuses the same MCP, no rebuild, no new name.

## Run local, online, or remote, with easy search switches

- Give every MCP a run where tag with three values. Local runs on the user machine, online runs at a public HTTPS endpoint, and remote runs on the user machine but is reached from outside through a secure tunnel or private network name.
- Pick the run place from the searches needed. Public sites work anywhere. Local machine files need local or remote. Cloud AI clients such as ChatGPT and Claude need online or remote, because they connect from their own cloud.
- Ship one search switches card in every MCP. Each place to search is a plain yes or no switch the user can click or say, saved as the default, changeable any time with no rebuild.
- Use the same switches every time. Public sites, Google web, GitHub, code search, Google Drive and other clouds, email and docs, and the local machine.
- Default the public switches to yes. Public sites, Google web, GitHub public, and code search start on, because more public paper is the point and nobody needs to argue about getting more of it.
- Default the private switches to the user saved choice, and ask once in plain words when no choice is saved. Local machine yes or no. Google Drive and clouds yes or no. Email and docs yes or no.
- Honor a switch that is off absolutely. That place is not searched, not sampled, and not mentioned as covered. Name it in the summary as switched off.
- Name a switch that is on but unreachable as a gap with its settling step. An online server cannot read a local machine by itself, and a local server cannot be reached by a cloud AI by itself. Route through the local agent, the connector, or the remote tunnel, or say plainly that route is missing.
- Keep private search results private. Local and cloud finds go to the user only and never into a public endpoint response for other callers, a repo, or a published card without the user saying so.
- Make the switches stupid easy. One card, yes or no beside each place, current state shown first, one tap or one word changes it. No settings maze, no re-asking a switch the user already set.

## Use an existing MCP before creating one

- Search for an official MCP server from the website or repo owner first, in their developer docs and their GitHub organization.
- Check the repo itself for an MCP server, an OpenAPI file, or a documented public API, in that order.
- Vet any found server before using it. Read its source, its permissions, its dependencies, and its last release, and pin the version you verified.
- Use the found MCP when it covers the description. Do not rebuild what already works.
- Create a new MCP only for the part no existing MCP covers, and say plainly which part that is.
- Never wrap a site in a way that bypasses its login, its paywall, or its stated access limits. A login only site stays a browser task unless the user supplies their own authorized access.

## Make an MCP out of any GitHub repo, or anything brought up

- Treat any GitHub repo, website, tool, dataset, or plain thing the user or anyone brings up as MCP material. This comes up constantly, so the route is automatic and needs no special order.
- Use the plain test. If it can be found in a Google search, reached online, or reached remotely, it can be made into an MCP. That is the point. Searchable and reachable means wrappable, with the route ladder below deciding how.
- Inspect a repo first with `scripts/inspect_github.py` in this skill's own folder. It reads the public GitHub API and returns the route verdict plus a ready tools file.
- Follow the verdict in order. Use the existing MCP when the repo ships one. Wrap the API when the repo documents one or carries an OpenAPI spec. Wrap the CLI when the repo ships code, vetted first and installed isolated, run local or remote behind MCP tools. Wrap the repo data when the repo is documents or a dataset, with search, tree, file, and readme tools.
- Vet before running any repo code. Read the install scripts and manifests, check what the code reads and sends, pin the commit verified, and never run unvetted code on a public endpoint.
- Apply the same ladder to anything else brought up. A website gets its official MCP, its API, or a created wrapper. A dataset gets search and read tools. A document set gets search and fetch tools with the tags on top.
- Name the route taken in the summary in one line, so the user knows whether an existing MCP was reused or a new one was created, and which part was created.

## Create the MCP when none exists

- Run the generator at `scripts/make_mcp.py` in this skill's own folder with the name, the description, and the source website or GitHub URL.
- HARD RULE: always run the generator. Never hand-write the server, CONNECT.md, or plugin files by copying templates out of the script. Hand-copying ships unsubstituted placeholders like `__NAME__` and default-only tools, and that output is garbage, not an MCP. If the generator cannot run, stop and say so plainly instead of improvising files.
- Give the generator a tools file when the description names specific tools. Each tool carries a name, a plain description, an input schema, and one handler.
- Prefer a documented public API handler over scraping a page. Scrape only public pages and keep the fetched text bounded.
- Keep the server stateless Streamable HTTP at one `/mcp` path. Do not build the retired SSE transport for a new server.
- No token bullshit. The endpoint is copy paste and put it into the AI, that is it. No bearer token, no OAuth, no header, no key in the pack, ever, unless the user explicitly asks for a lock or the MCP carries private data. A lock the user did not ask for breaks the whole point.
- Keep every secret in the host environment or the secure vault. Never write a token into the server, the plugin, the repo, or the connection pack file.
- Deploy to any public HTTPS host on port 443. Claude and ChatGPT connect from their own cloud, so a localhost or private network URL will not work for them.
- No vendor lock in, ever. The generated server is stdlib only Python plus a Dockerfile, so it runs anywhere: the user's own box or VPS, any Docker host, any open source PaaS or runtime. The endpoint itself needs no account, no token, no key, no vendor anything. A hosted platform such as Vercel is only one host option among many, never a requirement, and never named in the pack as the way.
- Generate the plugin box in the same run when the user wants an installable package. It holds the skill stub, `plugin.json`, `.claude-plugin/plugin.json`, `mcp.json`, and `.mcp.json`, all pointing at the one HTTPS endpoint.

## No API keys. Completely open, copy paste, done

- No API keys, no accounts, no tokens, none of that, ever, in anything this Creator makes right now. That is not what is being built. Enhancements around keys are a later decision, not part of this build.
- Every tool must work keyless against public sources. If a source needs a key, a login, or an account, that tool does not get built in this run; it is named as a gap with its settling step, and the rest of the MCP still ships complete.
- The pack states it in one line: API keys: none needed. When it is done, it is done. Copy paste the URL into the AI, that is it.
- Keep the whole exchange to the one line in and the connection pack out. Tell it what you want, and the other side is literally what it takes to connect to the top AI sources.

## Verify before calling it done

- Before any test passes, prove the output is real generated output: no `__NAME__`, `__DESCRIPTION__`, `__SOURCE_URL__`, or `__TOOLS__` placeholders anywhere in the generated files, and the tools/list count equals the tools file count. Default-only tools (describe/fetch) when the description named real tools means the build failed. Fix and rerun the generator, never patch around it by hand.
- Test the local server first with initialize, tools/list, and one real tools/call for every tool. On Windows the interpreter is `python`, not `python3` (python3 may be a broken shim); use whichever actually runs, hidden, no visible window.
- Test it the way the user will use it. A plain call with no token, no header, nothing but the endpoint must pass.
- Test the live HTTPS endpoint the same way after deploy. A deploy receipt alone is not proof.
- Fix and retest in the same run when a test fails. Report a tool as working only after its live call returns real data.
- Mark any tool you could not run live as untested in the connection pack, with the exact step that settles it.

## Enhance from GitHub and Google, LAST, after the normal build is done

- Order is the whole point, and it is fixed: first do what the Creator normally does. Build the MCP from the description, the named systems' known public patterns, and the generator. Verify it live. Only after that is done, run this pass. Never start a build here. Never start with a list hunt. A build that opens with searching instead of building is wrong, every time.
- Step one, GitHub: search GitHub for the request: the description words, the tool names, the source sites and systems named in it. Look for existing integrations, API clients, datasets, public lists, and official MCPs that cover any part of the description better than what was just built. Any list worth pulling from lives in a public GitHub repo (see the hard rule above).
- Step two, Google: go through Google for the same request: the description, each named system plus records or API, and the portal patterns the build relies on, then verify every lead on that system's own official site or developer documentation. Search engines are noisy and their snippets are never a source of truth: a snippet proves nothing, the official page does. Never scrape search-result pages as a data source in the built MCP.
- Fold in whatever genuinely enhances the MCP: add the tool, swap in the documented API over a scrape, add the source card, fix a wrong endpoint. Keep the same name, same tags, same pack shape. Do not add tools the description does not need just because they exist.
- Retest anything changed the same way as the verify step, live call included, before it goes in the pack. Mark anything found but not folded in as a named gap with its settling step.
- One line in the summary names what the pass found and what it changed, or that it found nothing better. Then hand back the pack.

## Hand back only the connection pack

- End with only what is needed to connect. Give the MCP name, the HTTPS `/mcp` URL, the auth type, and the tool list in plain words.
- Give the paste in steps for the top 10 services, plus Muse and OpenCode, exactly what each one asks for in its settings, one line paste where it takes one. Big AI apps: ChatGPT, Claude, Grok, Muse. IDEs: Cursor, VS Code, Antigravity. CLIs: Claude Code, Codex, Gemini CLI, OpenCode. App: Windsurf. All copy paste, no auth. Muse and OpenCode get their own paste lines in every pack, same shape as the rest.
- Give each client only its own snippet. Do not dump server code, build logs, or file trees on the user.
- Break the understanding down the same way every time, in this order: WHEN, WHO, WHERE, WHAT, HOW, WHY. Subject, action, and connection land in those slots, and every field, tool, and summary line follows that breakdown. What the user mentions fills its slot. What they do not mention stays blank, it does not get brought up, guessed, or padded. WHY stays last and only fills when the paper states it.
- Same pack every time. Every build hands back the identical shape: name, endpoint, auth, API key line, tools, changeable fields, top 10 pastes, one summary line. Only the values change, so anyone who has seen one pack can use every pack.
- Custom additions are brought up, never assumed. When a user wants their own stuff added, a source, a tool, a field, they say it in the description line and it goes in the same way, same pack out.
- Outside the top 10, the recommendation is fixed. Install at least one of the 10 services, connect the new MCP there first, then go inside that service and tell it to add the extra place needed. The connected service can see the endpoint, its tools, and its fields, so it does the conversion from the inside, fast and right. Never hand a user a conversion job cold when a connected top 10 service can do it.
- Portable by design. Any MCP this skill creates is one standard HTTPS endpoint that describes itself, tools/list is its menu, so opening it inside any of the top 10 shows exactly what it does and converting it to a service not on the list is pointing that service at the same URL with the same auth, no rebuild. A client that only speaks local stdio uses a bridge such as mcp-remote in front of the same endpoint. A client that only speaks REST gets a thin gateway over the same tools. The endpoint never changes, only the doorway.
- State one line on what already existed and what you created, so the user knows whether an official MCP was reused or a new one was built.

## Available connectors

- Any public HTTPS host for deploying the generated server (its own machine, a VPS, Docker, or any open source runtime). No vendor connector is required and none is assumed; deploy is plain server.py or the shipped Dockerfile behind TLS on port 443.
- GitHub (public API and web) for reading a source repo and finding its official MCP or API.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look for a maintained public API or MCP server on GitHub and the vendor's own developer docs, or build a custom connector. Public and reachable by anyone, or it does not go in.

## Websites

- [Model Context Protocol](https://modelcontextprotocol.io/) for the current transport and authorization spec. Verify the spec version there before building a new server.
- [Agent Skills](https://agentskills.io/) for the portable SKILL.md format. Verify frontmatter and folder rules there before packaging a plugin.

## Alternatives for better results

- Reuse an official MCP and add a thin skill on top when the tools exist but the workflow is the hard part.
- Bundle several small MCPs behind one endpoint when the description spans sites that belong together, and keep each tool name prefixed by its source.
- Ship the plugin box instead of a bare URL when the user will install the same setup on several AI clients or machines.
