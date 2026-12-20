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

| Project                                                          | Language   | What it is                                                                                                                                                           | Created    |
| ---------------------------------------------------------------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| [contexter-gallery](https://github.com/phil65/contexter-gallery) | TypeScript | Curated gallery of AI-generated Contexter documents (animations, CAD parts, and more)                                                                                | 2026-12-17 |
| [slopables](https://github.com/phil65/slopables)                 | TypeScript | A curated library of parametric CAD objects (from agent eval runs): source recipes in git, previews and STEP/GLB/3MF built in CI                                     | 2026-12-15 |
| [repodeck](https://github.com/phil65/repodeck)                   | TypeScript | Local-first multi-forge Git dashboard, dependency graph, upstream spec watchers, and outdated deps control plane                                                     | 2026-12-12 |
| [browze-rs](https://github.com/phil65/browze-rs)                 | Rust       | Unified async Rust API for hosted browser sessions (Steel, Browserbase, Kernel) and local Chromium with Python (PyO3), TypeScript/Bun (napi-rs), CLI, and MCP server | 2026-12-12 |
| [shlens](https://github.com/phil65/shlens)                       | Rust       | See what a shell command does before it runs: shell commands as a readable flow of operations (Rust + TS/Python bindings)                                            | 2026-12-09 |
| [jsonlscan](https://github.com/phil65/jsonlscan)                 | Rust       | Parallel filter, projection and aggregation over JSON Lines files (Rust core, Python, Node, CLI)                                                                     | 2026-12-07 |

#### Recently worked on

| Project                                                            | Language   | What it is                                                                                                                       | Updated    |
| ------------------------------------------------------------------ | ---------- | -------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| [contexter-skills](https://github.com/phil65/contexter-skills)     | Python     | Official Agent Skills for Contexter workspaces (VFS, Mermaid diagrams, Excalidraw drawings, Marp slides, OpenSCAD 3D parts, SVG) | 2026-12-20 |
| [agentpool-rs](https://github.com/phil65/agentpool-rs)             | Rust       | Native Rust desktop ACP v2 client built with Rune                                                                                | 2026-12-18 |
| [formcad](https://github.com/phil65/formcad)                       | TypeScript | WebAssembly + TypeScript B-Rep CAD engine powered by solidcore                                                                   | 2026-12-17 |
| [demoreel](https://github.com/phil65/demoreel)                     | TypeScript | Scripted product demo videos: Playwright scenarios with automatic cursor and zoom, rendered by OpenScreen                        | 2026-12-17 |
| [mcp-registry-index](https://github.com/phil65/mcp-registry-index) | TypeScript | Zero-dependency hybrid search client and daily GitHub Pages index for the official MCP Registry                                  | 2026-12-17 |
| [acp-web](https://github.com/phil65/acp-web)                       | TypeScript | Zero-dependency browser & web ACP client, in-browser BYOK-as-ACP agent shim, and local stdio-to-WebSocket ACP bridge             | 2026-12-17 |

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
