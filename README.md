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

| Project                                            | Language   | What it is                                                                                                   | Created    |
| -------------------------------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------ | ---------- |
| [tracestore](https://github.com/phil65/tracestore) | Rust       | Fast readers for the conversations coding agents keep on disk: Claude Code, Zed (Rust core, Python)          | 2026-12-27 |
| [formhouse](https://github.com/phil65/formhouse)   | TypeScript | Houses as data: rooms, roofs, stairs, furniture and cables, checked, built in three.js and changed by agents | 2026-12-26 |
| [agentblood](https://github.com/phil65/agentblood) | Shell      | Desktop client for ACP agents, written in Blood                                                              | 2026-12-23 |
| [mcp-blood](https://github.com/phil65/mcp-blood)   | Python     | Model Context Protocol (MCP) servers and clients for the Blood language                                      | 2026-12-23 |
| [oxmodel](https://github.com/phil65/oxmodel)       | Rust       | Pydantic v2 models from OpenAPI documents, fast (Rust core, Python, CLI)                                     | 2026-12-23 |
| [acp-blood](https://github.com/phil65/acp-blood)   | Python     | Agent Client Protocol (ACP) for the Blood language: types, codecs, agents and clients                        | 2026-12-23 |

#### Recently worked on

| Project                                                | Language   | What it is                                                                                                                        | Updated    |
| ------------------------------------------------------ | ---------- | --------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| [upathtools](https://github.com/phil65/upathtools)     | Python     | Async helpers, typed base classes and many filesystem implementations for fsspec and universal-pathlib                            | 2026-12-27 |
| [Searchly](https://github.com/phil65/Searchly)         | Python     | Unified async clients for web and news search APIs, built for AI agents                                                           | 2026-12-27 |
| [agentpool](https://github.com/phil65/agentpool)       | Python     | Unified hub for configuring and orchestrating AI agents in YAML, served over ACP, MCP, AG-UI, and OpenCode                        | 2026-12-27 |
| [githarbor-rs](https://github.com/phil65/githarbor-rs) | Rust       | Unified async Rust client for GitHub, GitLab, and Gitea/Forgejo with Python (PyO3), TypeScript/Bun (napi-rs), CLI, and MCP server | 2026-12-27 |
| [shlens](https://github.com/phil65/shlens)             | Rust       | See what a shell command does before it runs: shell commands as a readable flow of operations (Rust + TS/Python bindings)         | 2026-12-27 |
| [demoreel](https://github.com/phil65/demoreel)         | TypeScript | Scripted product demo videos: Playwright scenarios with automatic cursor and zoom, rendered by OpenScreen                         | 2026-12-27 |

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
