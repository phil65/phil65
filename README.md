### Hi, I'm Philipp

I build open-source tools, workspaces and libraries across Python, Rust and TypeScript. Before AI
did any of the heavy lifting, I spent a decade doing UI/UX and systems work across stacks:
Kodi (160 merged PRs to its C++ core, its default skin Estuary, Python add-ons and templated skin
markup), Qt desktop apps, web apps, terminal UIs and editor extensions.

Today most of it flows into **[agentpool](https://github.com/phil65/agentpool)**—an experimental
hub connecting AI agents over ACP, MCP and AG-UI—and **[Contexter](https://contexter.net)**, an AI
workspace built on a virtual file system where documents, slides, diagrams, tables, boards and maps
live in declarative text formats (Markdown, Marp, Mermaid, Typst, GeoJSON, JSON), so agents can
read, search, diff and edit them like code while every change comes back to you for review.

These days my AI agents maintain the whole stack: they plan, delegate tasks to other agents, run
the releases, sweeps, docs and reviews, and I steer.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/timeline-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/timeline-light.svg">
  <img alt="How my focus moved, 2012 to now: Kodi; desktop UI and data science; docs and static sites; LLM tooling; agents and agent protocols; agent-built projects. UI / UX across stacks runs through all of it." src="assets/timeline-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ecosystem-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/ecosystem-light.svg">
  <img alt="Active open-source ecosystem grouped by topic: agent apps and workspaces, desktop and CAD, docs and visuals, protocols and agent backends, tools and conversion, CLI and prompting, Python foundation, and search engines" src="assets/ecosystem-light.svg" width="100%">
</picture>

#### New projects

| Project                                                | Language   | What it is                                                                                                                        | Created    |
| ------------------------------------------------------ | ---------- | --------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| [acp-web](https://github.com/phil65/acp-web)           | TypeScript | Zero-dependency browser & web ACP client, in-browser BYOK-as-ACP agent shim, and local stdio-to-WebSocket ACP bridge              | 2026-12-06 |
| [clapshim](https://github.com/phil65/clapshim)         | Rust       | Instant native Rust clap frontend & shell-completion shim for any Python CLI (powered by clinspector)                             | 2026-12-06 |
| [formcad](https://github.com/phil65/formcad)           | TypeScript | WebAssembly + TypeScript B-Rep CAD engine powered by solidcore                                                                    | 2026-12-06 |
| [githarbor-rs](https://github.com/phil65/githarbor-rs) | Rust       | Unified async Rust client for GitHub, GitLab, and Gitea/Forgejo with Python (PyO3), TypeScript/Bun (napi-rs), CLI, and MCP server | 2026-12-06 |
| [docler-rs](https://github.com/phil65/docler-rs)       | Rust       | Document converters (local + remote OCR) to Markdown with real page boundaries, in Rust: library, CLI, HTTP API                   | 2026-12-02 |
| [pi-agent-sdk](https://github.com/phil65/pi-agent-sdk) | Python     | Unofficial async Python client for the pi coding agent's RPC mode                                                                 | 2026-11-30 |

#### Recently worked on

| Project                                                        | Language | What it is                                                                                                                       | Updated    |
| -------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| [clinspector](https://github.com/phil65/clinspector)           | Python   | Introspect Python CLI apps (Typer, Click, Cleo, Cappa, Cyclopts, argparse) into structured data                                  | 2026-12-06 |
| [mknodes](https://github.com/phil65/mknodes)                   | Python   | Build Markdown documentation in Python from composable, project-aware nodes                                                      | 2026-12-06 |
| [contexter-skills](https://github.com/phil65/contexter-skills) | Python   | Official Agent Skills for Contexter workspaces (VFS, Mermaid diagrams, Excalidraw drawings, Marp slides, OpenSCAD 3D parts, SVG) | 2026-12-06 |
| [pyt3client](https://github.com/phil65/pyt3client)             | Python   | Thin, typed Python client for T3 Code environments (MCP), with the pyt3 CLI                                                      | 2026-12-06 |
| [agentpool](https://github.com/phil65/agentpool)               | Python   | Unified hub for configuring and orchestrating AI agents in YAML, served over ACP, MCP, AG-UI, and OpenCode                       | 2026-12-05 |
| [datacook](https://github.com/phil65/datacook)                 | Python   | Qt desktop tool for pandas data analysis that records every transformation as replayable Python code                             | 2026-12-05 |

#### Inside agentpool

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/agentpool-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/agentpool-light.svg">
  <img alt="Inside agentpool: clients it serves, and its dependencies across my own packages, auto-generated from uv.lock" src="assets/agentpool-light.svg" width="100%">
</picture>

<details>
<summary>GitHub metrics</summary>

![Metrics](/github-metrics.svg)

</details>

<sub>The timeline is an approximation based on the repositories I maintain today; many older packages were deleted, archived or renamed.<br>
README built with [mknodes](https://github.com/phil65/mknodes) · project tables refreshed daily from GitHub · diagrams rendered from Mermaid ([`ecosystem.mmd`](assets/ecosystem.mmd), [`agentpool.mmd`](assets/agentpool.mmd)) with [mmd-viz](https://github.com/phil65/mmd-viz) · timeline drawn by [`scripts/generate.py`](scripts/generate.py) · all from [`data/profile.toml`](data/profile.toml).</sub>
