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

| Project                                                    | Language   | What it is                                                                                          | Created    |
| ---------------------------------------------------------- | ---------- | --------------------------------------------------------------------------------------------------- | ---------- |
| [formcloth](https://github.com/phil65/formcloth)           | TypeScript | Parametric 2D sewing patterns and lightweight 3D cloth draping in TypeScript                        | 2026-12-31 |
| [formshot](https://github.com/phil65/formshot)             | TypeScript | Pictures of 3D things from small text files, for agents: houses, people, any three.js page          | 2026-12-28 |
| [formmotion](https://github.com/phil65/formmotion)         | TypeScript | Graphics and clips as data, for agents: a small file becomes an animated SVG or a clip              | 2026-12-28 |
| [formfolk](https://github.com/phil65/formfolk)             | TypeScript | People as data: a small text file becomes a 3D person that walks, looks and smiles                  | 2026-12-28 |
| [t3client-blood](https://github.com/phil65/t3client-blood) | Python     | Typed client for T3 Code environments, written in Blood (library and CLI)                           | 2026-12-28 |
| [tracestore](https://github.com/phil65/tracestore)         | Rust       | Fast readers for the conversations coding agents keep on disk: Claude Code, Zed (Rust core, Python) | 2026-12-27 |

#### Recently worked on

| Project                                              | Language   | What it is                                                                                             | Updated    |
| ---------------------------------------------------- | ---------- | ------------------------------------------------------------------------------------------------------ | ---------- |
| [acptui](https://github.com/phil65/acptui)           | Python     | Terminal UI for AI coding agents, built on ACP v2                                                      | 2027-01-01 |
| [framesheet](https://github.com/phil65/framesheet)   | TypeScript | Frame-accurate contact sheets and motion maps for animated SVG and HTML, for humans and AI agents      | 2027-01-01 |
| [promptantic](https://github.com/phil65/promptantic) | Python     | Terminal forms for JSON Schemas and Python types (Textual or prompt-toolkit)                           | 2027-01-01 |
| [Searchly](https://github.com/phil65/Searchly)       | Python     | Unified async clients for web and news search APIs, built for AI agents                                | 2027-01-01 |
| [upathtools](https://github.com/phil65/upathtools)   | Python     | Async helpers, typed base classes and many filesystem implementations for fsspec and universal-pathlib | 2027-01-01 |
| [exxec](https://github.com/phil65/exxec)             | Python     | Unified async API to run code and commands locally, in Docker, over SSH, or in cloud sandboxes         | 2027-01-01 |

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
