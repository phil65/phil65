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

| Project                                                            | Language   | What it is                                                                                                   | Created    |
| ------------------------------------------------------------------ | ---------- | ------------------------------------------------------------------------------------------------------------ | ---------- |
| [shlens](https://github.com/phil65/shlens)                         | Rust       | See what a shell command does before it runs: shell commands as a readable flow of operations (Rust, Python) | 2026-12-09 |
| [jsonlscan](https://github.com/phil65/jsonlscan)                   | Rust       | Parallel filter, projection and aggregation over JSON Lines files (Rust core, Python, Node, CLI)             | 2026-12-07 |
| [stdiorpc](https://github.com/phil65/stdiorpc)                     | Rust       | Fast Rust-backed framed stdio (NDJSON & Content-Length) and zero-copy JSON-RPC 2.0 core for Python           | 2026-12-06 |
| [ghost-prompt](https://github.com/phil65/ghost-prompt)             | TypeScript | Zero-dependency core for in-browser WebGPU & local-LLM ghost-text prompt and prose autocompletion            | 2026-12-06 |
| [anyvoice-rs](https://github.com/phil65/anyvoice-rs)               | Rust       | Fast async Rust Text-to-Speech library with CLI, napi-rs (Node/Bun/TS), and PyO3 (Python) bindings           | 2026-12-06 |
| [mcp-registry-index](https://github.com/phil65/mcp-registry-index) | TypeScript | Zero-dependency hybrid search client and daily GitHub Pages index for the official MCP Registry              | 2026-12-06 |

#### Recently worked on

| Project                                            | Language | What it is                                                                                                     | Updated    |
| -------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------------- | ---------- |
| [agentpool](https://github.com/phil65/agentpool)   | Python   | Unified hub for configuring and orchestrating AI agents in YAML, served over ACP, MCP, AG-UI, and OpenCode     | 2026-12-12 |
| [upathtools](https://github.com/phil65/upathtools) | Python   | Async helpers, typed base classes and many filesystem implementations for fsspec and universal-pathlib         | 2026-12-12 |
| [aclientp](https://github.com/phil65/aclientp)     | Python   | Agent Client Protocol (ACP) for Python: typed v1 and draft v2, checked against the upstream schema             | 2026-12-12 |
| [evented](https://github.com/phil65/evented)       | Python   | Async event sources (file watching, webhooks, email, cron) with typed pydantic events and an event manager     | 2026-12-12 |
| [schemez](https://github.com/phil65/schemez)       | Python   | Pydantic toolkit for function schemas, JSON Schema to model conversion, tool code generation and config models | 2026-12-12 |
| [Searchly](https://github.com/phil65/Searchly)     | Python   | Unified async clients for web and news search APIs, built for AI agents                                        | 2026-12-12 |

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
