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

| Project                                                            | Language   | What it is                                                                                                           | Created    |
| ------------------------------------------------------------------ | ---------- | -------------------------------------------------------------------------------------------------------------------- | ---------- |
| [stdiorpc](https://github.com/phil65/stdiorpc)                     | Rust       | Fast Rust-backed framed stdio (NDJSON & Content-Length) and zero-copy JSON-RPC 2.0 core for Python                   | 2026-12-06 |
| [ghost-prompt](https://github.com/phil65/ghost-prompt)             | TypeScript | Zero-dependency core for in-browser WebGPU & local-LLM ghost-text prompt and prose autocompletion                    | 2026-12-06 |
| [anyvoice-rs](https://github.com/phil65/anyvoice-rs)               | Rust       | Fast async Rust Text-to-Speech library with CLI, napi-rs (Node/Bun/TS), and PyO3 (Python) bindings                   | 2026-12-06 |
| [mcp-registry-index](https://github.com/phil65/mcp-registry-index) | TypeScript | Zero-dependency hybrid search client and daily GitHub Pages index for the official MCP Registry                      | 2026-12-06 |
| [acp-web](https://github.com/phil65/acp-web)                       | TypeScript | Zero-dependency browser & web ACP client, in-browser BYOK-as-ACP agent shim, and local stdio-to-WebSocket ACP bridge | 2026-12-06 |
| [clapshim](https://github.com/phil65/clapshim)                     | Rust       | Instant native Rust clap frontend & shell-completion shim for any Python CLI (powered by clinspector)                | 2026-12-06 |

#### Recently worked on

| Project                                                | Language   | What it is                                                                                                      | Updated    |
| ------------------------------------------------------ | ---------- | --------------------------------------------------------------------------------------------------------------- | ---------- |
| [aclientp](https://github.com/phil65/aclientp)         | Python     | Agent Client Protocol (ACP) for Python: typed v1 and draft v2, checked against the upstream schema              | 2026-12-07 |
| [agentpool](https://github.com/phil65/agentpool)       | Python     | Unified hub for configuring and orchestrating AI agents in YAML, served over ACP, MCP, AG-UI, and OpenCode      | 2026-12-07 |
| [demoreel](https://github.com/phil65/demoreel)         | TypeScript | Scripted product demo videos: Playwright scenarios with automatic cursor and zoom, rendered by OpenScreen       | 2026-12-07 |
| [docler-rs](https://github.com/phil65/docler-rs)       | Rust       | Document converters (local + remote OCR) to Markdown with real page boundaries, in Rust: library, CLI, HTTP API | 2026-12-06 |
| [upathtools](https://github.com/phil65/upathtools)     | Python     | Async helpers, typed base classes and many filesystem implementations for fsspec and universal-pathlib          | 2026-12-06 |
| [pi-agent-sdk](https://github.com/phil65/pi-agent-sdk) | Python     | Unofficial async Python client for the pi coding agent's RPC mode                                               | 2026-12-06 |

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
