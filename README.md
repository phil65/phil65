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

<details>
<summary>Mermaid source</summary>

```mmd
block-beta
  columns 3
  block:apps["Agent apps & workspaces"]:1
    columns 2
    agentpool__203["agentpool ★203"] agentpool_rs["agentpool-rs"] acptui Contexter
  end
  block:desktop["Desktop & CAD"]:1
    columns 2
    PrettyQt datacook cutepandas formcad
  end
  block:docs["Docs, visuals & demos"]:1
    columns 2
    mknodes mmd_viz["mmd-viz"] framesheet demoreel
  end
  block:proto["Protocols & agent backends"]:1
    columns 2
    aclientp clawd_code_sdk["clawd-code-sdk"] codexed pyt3client pi_agent_sdk["pi-agent-sdk"] tokonomics
  end
  block:tools["Tools, I/O & conversion"]:1
    columns 2
    exxec docler_rs["docler-rs"] githarbor_rs["githarbor-rs"] searchly evented anyvoice
  end
  block:prompt["CLI, prompting & templates"]:1
    columns 2
    clinspector clapshim promptantic slashed toprompt jinjarope
  end
  block:found["Python foundation"]:2
    columns 5
    anyenv upathtools schemez epregistry yamling
  end
  block:search["Search engines"]:1
    columns 2
    ripgrep_rs["ripgrep-rs"] sublime_search["sublime-search"]
  end
  class apps cyan
  class desktop orange
  class docs pink
  class proto violet
  class tools blue
  class prompt amber
  class found emerald
  class search indigo
```

</details>

#### New projects

| Project                                                        | Language   | What it is                                                                                                                        | Created    |
| -------------------------------------------------------------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| [clapshim](https://github.com/phil65/clapshim)                 | Rust       | Instant native Rust clap frontend & shell-completion shim for any Python CLI (powered by clinspector)                             | 2026-12-06 |
| [formcad](https://github.com/phil65/formcad)                   | TypeScript | WebAssembly + TypeScript B-Rep CAD engine powered by solidcore                                                                    | 2026-12-06 |
| [githarbor-rs](https://github.com/phil65/githarbor-rs)         | Rust       | Unified async Rust client for GitHub, GitLab, and Gitea/Forgejo with Python (PyO3), TypeScript/Bun (napi-rs), CLI, and MCP server | 2026-12-06 |
| [docler-rs](https://github.com/phil65/docler-rs)               | Rust       | Document converters (local + remote OCR) to Markdown with real page boundaries, in Rust: library, CLI, HTTP API                   | 2026-12-02 |
| [pi-agent-sdk](https://github.com/phil65/pi-agent-sdk)         | Python     | Unofficial async Python client for the pi coding agent's RPC mode                                                                 | 2026-11-30 |
| [contexter-skills](https://github.com/phil65/contexter-skills) | Python     | Official Agent Skills for Contexter workspaces (VFS, Mermaid diagrams, Excalidraw drawings, Marp slides, OpenSCAD 3D parts, SVG)  | 2026-11-28 |

#### Recently worked on

| Project                                              | Language | What it is                                                                                                                                                                                                | Updated    |
| ---------------------------------------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| [clinspector](https://github.com/phil65/clinspector) | Python   | Introspect Python CLI apps (Typer, Click, Cleo, Cappa, Cyclopts, argparse) into structured data                                                                                                           | 2026-12-06 |
| [mknodes](https://github.com/phil65/mknodes)         | Python   | Build Markdown documentation in Python from composable, project-aware nodes                                                                                                                               | 2026-12-06 |
| [pyt3client](https://github.com/phil65/pyt3client)   | Python   | Thin, typed Python client for T3 Code environments (MCP), with the pyt3 CLI                                                                                                                               | 2026-12-06 |
| [agentpool](https://github.com/phil65/agentpool)     | Python   | A unified agent orchestration hub that lets you configure and manage multiple AI agents (native, ACP, AGUI, Claude Code) via YAML, and exposes them through standardized protocols (ACP/OpenCode Server). | 2026-12-05 |
| [datacook](https://github.com/phil65/datacook)       | Python   | Qt desktop tool for pandas data analysis that records every transformation as replayable Python code                                                                                                      | 2026-12-05 |
| [schemez](https://github.com/phil65/schemez)         | Python   | Pydantic toolkit for function schemas, JSON Schema to model conversion, tool code generation and config models                                                                                            | 2026-12-03 |

#### Inside agentpool

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/agentpool-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/agentpool-light.svg">
  <img alt="Inside agentpool: clients it serves, protocols and agent backends, tools and search, prompting and UI, foundation libraries, and mknodes for docs" src="assets/agentpool-light.svg" width="100%">
</picture>

<details>
<summary>Mermaid source</summary>

```mmd
block-beta
  columns 3
  block:serves["Serves"]:1
    columns 2
    Zed Toad OpenCode acptui agentpool_rs["agentpool-rs"]
  end
  hub["agentpool ★203<br/>agents of every kind<br/>in one YAML file<br/>ACP · MCP · AG-UI"]
  block:proto["Protocols & backends"]:1
    columns 2
    aclientp clawd_code_sdk["clawd-code-sdk"] codexed pyt3client tokonomics
  end
  block:tools["Tools & search"]:2
    columns 4
    exxec docler_rs["docler-rs"] ripgrep_rs["ripgrep-rs"] sublime_search["sublime-search"] searchly evented anyvoice
  end
  block:prompt["Prompting & UI"]:1
    columns 2
    promptantic slashed toprompt jinjarope
  end
  block:found["Foundation"]:2
    columns 5
    anyenv upathtools schemez epregistry yamling
  end
  block:docs["Docs"]:1
    columns 1
    mknodes
  end
  serves --> hub
  hub --> proto
  hub --> tools
  hub --> prompt
  tools --> found
  docs --> found
  class serves cyan
  class hub hub
  class proto violet
  class tools blue
  class prompt amber
  class found emerald
  class docs pink
```

</details>

<details>
<summary>GitHub metrics</summary>

![Metrics](/github-metrics.svg)

</details>

<sub>The timeline is an approximation based on the repositories I maintain today; many older packages were deleted, archived or renamed.<br>
README built with [mknodes](https://github.com/phil65/mknodes) · project tables refreshed daily from GitHub · diagrams rendered from Mermaid with [mmd-viz](https://github.com/phil65/mmd-viz) · timeline drawn by [`scripts/generate.py`](scripts/generate.py) · all from [`data/profile.toml`](data/profile.toml).</sub>
