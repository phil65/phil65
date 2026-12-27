# /// script
# requires-python = ">=3.13"
# dependencies = ["mknodes>=5,<6"]
# ///
"""Build the profile README and its graphics from data/profile.toml.

Usage:
    uv run scripts/generate.py            # README.md, assets/*.svg, assets/ecosystem.mmd
    uv run scripts/generate.py --fetch    # refresh data/repos.json from the GitHub API first

- timeline-{dark,light}.svg: drawn here (zero-JS: CSS keyframes + SMIL, system fonts).
- ecosystem.mmd: a Mermaid block-beta diagram written here, rendered to
  ecosystem-{dark,light}.svg by mmd-viz (needs Node / npx).
- README.md: built with mknodes (GitHub flavour).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import tomllib
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

import mknodes as mk

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "profile.toml"
REPOS = ROOT / "data" / "repos.json"
AGENTPOOL_DEPS = ROOT / "data" / "agentpool_deps.json"
ASSETS = ROOT / "assets"
USER = "phil65"

SANS = (
    "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
)
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"

THEMES = {
    "dark": {
        "bg1": "#0d1117",
        "bg2": "#131a2a",
        "border": "#30363d",
        "panel": "#161b22",
        "panel_border": "#262c36",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "faint": "#21262d",
        "chip_alpha": 0.12,
        "colors": {
            "pink": "#f472b6",
            "orange": "#fb923c",
            "blue": "#60a5fa",
            "amber": "#fbbf24",
            "green": "#34d399",
            "violet": "#a78bfa",
            "indigo": "#818cf8",
            "cyan": "#22d3ee",
            "neutral": "#8b949e",
        },
    },
    "light": {
        "bg1": "#ffffff",
        "bg2": "#f3f5fa",
        "border": "#d0d7de",
        "panel": "#f6f8fa",
        "panel_border": "#d8dee4",
        "text": "#1f2328",
        "muted": "#59636e",
        "faint": "#e6e9ee",
        "chip_alpha": 0.10,
        "colors": {
            "pink": "#db2777",
            "orange": "#c2410c",
            "blue": "#2563eb",
            "amber": "#a16207",
            "green": "#059669",
            "violet": "#7c3aed",
            "indigo": "#4f46e5",
            "cyan": "#0891b2",
            "neutral": "#59636e",
        },
    },
}


# --- helpers -----------------------------------------------------------------------------


def text_width(s: str, size: float) -> float:
    """Rough width of a system sans-serif string (wide enough for Segoe UI / Helvetica)."""
    wide = sum(1 for c in s if c.isupper() or c in "mwMW★")
    narrow = sum(1 for c in s if c in "ilj.,·:;'| ")
    return size * (0.56 * len(s) + 0.14 * wide - 0.24 * narrow)


def t(
    x: float, y: float, s: str, cls: str, anchor: str = "start", extra: str = ""
) -> str:
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    return f'<text x="{x:g}" y="{y:g}" class="{cls}"{a}{extra}>{escape(s)}</text>'


def fill_stars(label: str, stars: dict[str, int]) -> str:
    return re.sub(r"\{stars:([^}]+)\}", lambda m: str(stars.get(m.group(1), 0)), label)


def svg_doc(
    w: int, h: int, label: str, style: str, body: list[str], theme: dict
) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
        f'height="{h}" role="img" aria-label="{escape(label)}">'
        f"<title>{escape(label)}</title>"
        f"<style>{style}</style>"
        "<defs>"
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{theme["bg1"]}"/>'
        f'<stop offset="1" stop-color="{theme["bg2"]}"/></linearGradient>'
        "</defs>"
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="url(#bg)" '
        f'stroke="{theme["border"]}"/>' + "".join(body) + "</svg>\n"
    )


def base_css(theme: dict) -> str:
    return (
        f"text{{font-family:{SANS};fill:{theme['text']}}}"
        f".title{{font-size:18px;font-weight:700}}"
        f".sub{{font-size:12.5px;fill:{theme['muted']}}}"
        f".muted{{fill:{theme['muted']}}}"
        f".mono{{font-family:{MONO}}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    )


# --- timeline ----------------------------------------------------------------------------

T_W = 1000
GAP = 12


def wrap(s: str, size: float, width: float) -> list[str]:
    lines: list[str] = []
    for word in s.split():
        if lines and text_width(f"{lines[-1]} {word}", size) <= width:
            lines[-1] += f" {word}"
        else:
            lines.append(word)
    return lines


def render_timeline(cfg: dict, theme: dict) -> str:
    """Periods as columns of topics, joined by an axis, with a UI / UX rail underneath."""
    c = theme["colors"]
    ui_col = c["pink"]
    periods = cfg["period"]
    n = len(periods)
    cw = (T_W - 64 - (n - 1) * GAP) / n
    cols = [32 + i * (cw + GAP) for i in range(n)]
    inner = cw - 30

    axis_y, card_y = 104, 126
    wrapped = [[wrap(tp, 12, inner) for tp in p["topics"]] for p in periods]
    card_h = 46 + max(sum(len(w) * 15 + 7 for w in ws) for ws in wrapped) + 4
    rail_top = card_y + card_h + 20
    ui_wrapped = [wrap(p["ui"], 12, cw - 12) for p in periods]
    rail_y = rail_top + 42
    band_bottom = rail_y + 26 + max(len(w) for w in ui_wrapped) * 15 + 6
    note = cfg.get("footnote")
    h = int(band_bottom + (40 if note else 32))

    body: list[str] = [
        t(32, 40, cfg["title"], "title"),
        t(32, 60, cfg["subtitle"], "sub"),
    ]
    defs: list[str] = []
    centers = [x + cw / 2 for x in cols]

    # axis through all period nodes, with a gradient across the period colours
    stops = "".join(
        f'<stop offset="{i / (n - 1):.3f}" stop-color="{c[p["color"]]}"/>'
        for i, p in enumerate(periods)
    )
    # userSpaceOnUse: a bounding-box gradient on a zero-height line would not render at all
    defs.append(
        f'<linearGradient id="axis" gradientUnits="userSpaceOnUse" x1="{centers[0]:.1f}" '
        f'x2="{centers[-1]:.1f}" y1="0" y2="0">{stops}</linearGradient>'
    )
    defs.append(f'<path id="ax" d="M{centers[0]:.1f} {axis_y} H{centers[-1]:.1f}"/>')
    body.append(
        f'<path d="M{centers[0]:.1f} {axis_y} H{centers[-1]:.1f}" stroke="url(#axis)" '
        'stroke-width="2" fill="none" pathLength="1" class="draw"/>'
    )
    body.append(
        f'<circle r="3" fill="{theme["text"]}" opacity=".8"><animateMotion dur="6s" repeatCount="indefinite" '
        'begin="-1s"><mpath href="#ax"/></animateMotion></circle>'
    )

    for i, (p, x, cx) in enumerate(zip(periods, cols, centers)):
        col = c[p["color"]]
        last = i == n - 1
        d = f"animation-delay:{0.15 + i * 0.12:.2f}s"
        # period node + years
        body.append(
            t(
                cx,
                axis_y - 14,
                p["years"],
                "years",
                "middle",
                f' style="fill:{col};{d}"',
            )
        )
        body.append(
            f'<circle cx="{cx:.1f}" cy="{axis_y}" r="6" fill="{theme["bg1"]}" stroke="{col}" '
            f'stroke-width="2.5" class="pop" style="{d}"/>'
        )
        if last:
            body.append(f'<circle cx="{cx:.1f}" cy="{axis_y}" r="2.5" fill="{col}"/>')
            body.append(
                f'<circle class="ping" cx="{cx:.1f}" cy="{axis_y}" r="6" fill="none" stroke="{col}"/>'
            )
        body.append(
            f'<line x1="{cx:.1f}" y1="{axis_y + 6}" x2="{cx:.1f}" y2="{card_y}" stroke="{col}" '
            'stroke-opacity=".5" stroke-dasharray="2 3"/>'
        )
        # card
        g = [
            (
                f'<rect x="{x:.1f}" y="{card_y}" width="{cw:.1f}" height="{card_h}" rx="10" '
                f'fill="{theme["panel"]}" stroke="{col if last else theme["panel_border"]}" '
                f'stroke-opacity="{0.6 if last else 1}"/>'
            ),
            f'<rect x="{x + 14:.1f}" y="{card_y}" width="28" height="2" rx="1" fill="{col}"/>',
            t(x + 14, card_y + 26, p["name"], "era"),
        ]
        y = card_y + 50
        for lines in wrapped[i]:
            g.append(f'<circle cx="{x + 17:.1f}" cy="{y - 4}" r="2.5" fill="{col}"/>')
            for j, line in enumerate(lines):
                g.append(t(x + 26, y + j * 15, line, "topic"))
            y += len(lines) * 15 + 7
        body.append(
            f'<g class="card" style="animation-delay:{0.3 + i * 0.12:.2f}s">{"".join(g)}</g>'
        )

    # UI / UX rail: the thread that runs through every period
    body.append(
        f'<rect x="32" y="{rail_top}" width="{T_W - 64}" height="{band_bottom - rail_top:.0f}" rx="10" '
        f'fill="{ui_col}" fill-opacity="{theme["chip_alpha"] * 0.6:.3f}" stroke="{ui_col}" stroke-opacity=".3"/>'
    )
    body.append(
        t(
            46,
            rail_top + 21,
            cfg["ui_label"].upper(),
            "ptitle",
            extra=f' style="fill:{ui_col}"',
        )
    )
    rail = f"M{centers[0]:.1f} {rail_y} H{centers[-1]:.1f}"
    defs.append(f'<path id="rl" d="{rail}"/>')
    body.append(
        f'<path d="{rail}" stroke="{ui_col}" stroke-width="2" stroke-opacity=".7" fill="none" '
        'stroke-dasharray="4 4" class="flow"/>'
    )
    for i, cx in enumerate(centers):
        body.append(
            f'<circle cx="{cx:.1f}" cy="{rail_y}" r="5" fill="{theme["bg1"]}" stroke="{ui_col}" '
            f'stroke-width="2" class="pop" style="animation-delay:{0.6 + i * 0.12:.2f}s"/>'
        )
        for j, line in enumerate(ui_wrapped[i]):
            body.append(
                t(
                    cx,
                    rail_y + 24 + j * 15,
                    line,
                    "ui",
                    "middle",
                    f' style="animation-delay:{0.7 + i * 0.12:.2f}s"',
                )
            )
    body.append(
        f'<circle r="3.5" fill="{ui_col}"><animateMotion dur="6s" repeatCount="indefinite" '
        'begin="-3s"><mpath href="#rl"/></animateMotion></circle>'
    )

    if note:
        body.append(t(T_W - 32, h - 16, note, "foot", "end"))

    css = base_css(theme) + (
        f".foot{{font-size:11px;font-style:italic;fill:{theme['muted']}}}"
        ".years{font-size:13px;font-weight:700;animation:fade .6s ease-out both}"
        ".era{font-size:14px;font-weight:700}"
        ".topic{font-size:12px}"
        f".ptitle{{font-size:10.5px;font-weight:700;letter-spacing:.1em}}"
        ".ui{font-size:12px;animation:fade .6s ease-out both}"
        ".card{animation:fade .7s ease-out both}"
        ".pop{transform-box:fill-box;transform-origin:center;animation:pop .5s cubic-bezier(.3,1.6,.5,1) both}"
        ".draw{stroke-dasharray:1;animation:draw 1.2s ease-out both}"
        ".flow{animation:flow 6s linear infinite}"
        ".ping{transform-box:fill-box;transform-origin:center;animation:ping 2s ease-out infinite}"
        "@keyframes fade{from{opacity:0}}"
        "@keyframes pop{from{transform:scale(0)}}"
        "@keyframes draw{from{stroke-dashoffset:1}}"
        "@keyframes flow{to{stroke-dashoffset:-48}}"
        "@keyframes ping{0%{transform:scale(1);opacity:.9}100%{transform:scale(2.6);opacity:0}}"
    )
    body.insert(0, f"<defs>{''.join(defs)}</defs>")
    return svg_doc(T_W, h, f"{USER}: {cfg['subtitle']}", css, body, theme)


# --- ecosystem (Mermaid -> mmd-viz) ------------------------------------------------------


def node_id(name: str) -> str:
    return re.sub(r"\W", "_", name.split("<")[0])


def block_mermaid(cfg: dict, stars: dict[str, int]) -> str:
    """Render a Mermaid block-beta diagram (panels via `class <block> <accent>`)."""
    lines = ["block-beta", f"  columns {cfg['columns']}"]
    classes = []
    for b in cfg["block"]:
        if b.get("hub"):
            label = "<br/>".join(fill_stars(x, stars) for x in b["label"])
            lines.append(f'  {b["id"]}["{label}"]')
            classes.append(f"  class {b['id']} hub")
            continue
        span = b.get("span", 1)
        lines.append(f'  block:{b["id"]}["{b["name"]}"]:{span}')
        lines.append(f"    columns {b.get('columns', 2)}")
        nodes = []
        for raw in b["packages"]:
            p = fill_stars(raw, stars)
            nodes.append(
                p if re.fullmatch(r"[A-Za-z_]\w*", p) else f'{node_id(p)}["{p}"]'
            )
        lines.append("    " + " ".join(nodes))
        lines.append("  end")
        classes.append(f"  class {b['id']} {b['color']}")
    lines += [f"  {a} --> {b}" for a, b in cfg.get("edges", [])]
    return "\n".join([*lines, *classes]) + "\n"


def render_mermaid(src: Path, out: Path, theme: str, cfg: dict) -> None:
    cmd = [
        "npx", "-y", f"mmd-viz@{cfg['mmd_viz']}", str(src), "--theme", theme,
        "--title", cfg["title"], "--footer", cfg["footer"], "-o", str(out),
    ]  # fmt: skip
    subprocess.run(cmd, check=True)


# --- README (mknodes, GitHub flavour) ----------------------------------------------------


def picture(name: str, alt: str) -> str:
    return (
        "<picture>\n"
        f'  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">\n'
        f'  <source media="(prefers-color-scheme: light)" srcset="assets/{name}-light.svg">\n'
        f'  <img alt="{escape(alt)}" src="assets/{name}-light.svg" width="100%">\n'
        "</picture>"
    )


def select_repos(
    repos: list[dict[str, object]],
    *,
    sort_by: str,
    limit: int,
    exclude: set[str],
) -> list[dict[str, object]]:
    candidates = [
        r for r in repos if not r.get("archived") and str(r["name"]) not in exclude
    ]
    candidates.sort(key=lambda r: str(r.get(sort_by) or ""), reverse=True)
    return candidates[:limit]


def repo_table(
    repos: list[dict[str, object]], *, date_field: str, date_label: str
) -> mk.MkTable:
    rows = [
        {
            "Project": f"[{r['name']}]({r['url']})",
            "Language": str(r.get("language") or ""),
            "What it is": str(r.get("description") or "").replace("|", "\\|"),
            date_label: str(r.get(date_field) or "")[:10],
        }
        for r in repos
    ]
    return mk.MkTable(rows)


def build_readme(cfg: dict, repos: list[dict[str, object]]) -> str:
    rd = cfg["readme"]
    page = mk.MkPage()
    page += mk.MkHeader(rd["greeting"], level=3)
    page += mk.MkText(rd["intro"].strip())
    # raw HTML via MkText: MkHtmlBlock drops its wrapper element in the GitHub flavour
    page += mk.MkText(picture("timeline", rd["timeline_alt"]))
    page += mk.MkText(picture("ecosystem", cfg["ecosystem"]["alt"]))

    new_cfg = rd["new_projects"]
    new_repos = select_repos(
        repos,
        sort_by="created_at",
        limit=new_cfg["limit"],
        exclude=set(new_cfg.get("exclude", [])),
    )
    page += mk.MkHeader(new_cfg["title"], level=4)
    page += repo_table(new_repos, date_field="created_at", date_label="Created")

    recent_cfg = rd["recent_projects"]
    recent_exclude = set(recent_cfg.get("exclude", []))
    if recent_cfg.get("exclude_new", True):
        recent_exclude.update(str(r["name"]) for r in new_repos)
    recent_repos = select_repos(
        repos,
        sort_by="pushed_at",
        limit=recent_cfg["limit"],
        exclude=recent_exclude,
    )
    page += mk.MkHeader(recent_cfg["title"], level=4)
    page += repo_table(recent_repos, date_field="pushed_at", date_label="Updated")

    page += mk.MkHeader(rd["agentpool_heading"], level=4)
    page += mk.MkText(picture("agentpool", cfg["agentpool"]["alt"]))

    page += mk.MkDetailsBlock("![Metrics](/github-metrics.svg)", title="GitHub metrics")
    page += mk.MkText(
        "<sub>" + "<br>\n".join(rd["footnote"].strip().splitlines()) + "</sub>"
    )
    md = page.to_markdown(flavor="github")
    return re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"


# --- main --------------------------------------------------------------------------------


def fetch_repos() -> list[dict[str, object]]:
    """All public source repos of USER from the GitHub API (GITHUB_TOKEN optional)."""
    out: list[dict[str, object]] = []
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-generator",
    }
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    page = 1
    while True:
        url = f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers)) as r:
            batch = json.load(r)
        if not batch:
            break
        for repo in batch:
            if repo.get("fork") or repo["name"] == USER:
                continue
            out.append(
                {
                    "name": repo["name"],
                    "url": repo["html_url"],
                    "description": (repo.get("description") or "").strip(),
                    "language": repo.get("language") or "",
                    "stars": repo["stargazers_count"],
                    "created_at": repo.get("created_at") or "",
                    "pushed_at": repo.get("pushed_at") or "",
                    "archived": bool(repo.get("archived")),
                }
            )
        page += 1
    return sorted(out, key=lambda r: str(r["name"]).lower())


def norm_pkg(name: str) -> str:
    return name.lower().replace("_", "-")


def parse_lock_deps(
    lock: dict, root_pkg: str, own_packages: set[str]
) -> dict[str, object]:
    """Extract the dependency subgraph of root_pkg restricted to own_packages."""
    pkgs = {norm_pkg(p["name"]): p for p in lock.get("package", [])}
    root_norm = norm_pkg(root_pkg)
    root = pkgs[root_norm]

    def dep_specs(items: list[dict]) -> list[tuple[str, tuple[str, ...]]]:
        specs: list[tuple[str, tuple[str, ...]]] = []
        for d in items:
            name = norm_pkg(str(d["name"]))
            raw_extra = d.get("extra") or []
            extras = (
                (norm_pkg(raw_extra),)
                if isinstance(raw_extra, str)
                else tuple(norm_pkg(str(e)) for e in raw_extra)
            )
            specs.append((name, extras))
        return specs

    def pkg_dep_items(pkg: dict, extra: str | None) -> list[dict]:
        if extra is None:
            return pkg.get("dependencies", [])
        for key, items in pkg.get("optional-dependencies", {}).items():
            if norm_pkg(key) == extra:
                return items
        return []

    direct_specs = [
        (name, extras)
        for name, extras in dep_specs(root.get("dependencies", []))
        if name in own_packages and name != root_norm
    ]
    optional_specs = [
        (name, extras)
        for items in root.get("optional-dependencies", {}).values()
        for name, extras in dep_specs(items)
        if name in own_packages and name != root_norm
    ]
    docs_specs = [
        (name, extras)
        for name, extras in dep_specs(root.get("dev-dependencies", {}).get("docs", []))
        if name in own_packages and name != root_norm
    ]

    direct = {name for name, _ in direct_specs}
    optional = {name for name, _ in optional_specs} - direct
    docs_direct = {name for name, _ in docs_specs}

    runtime = set(direct | optional)
    edge_sets: dict[str, set[str]] = {root_norm: set(direct | optional)}
    queue: list[tuple[str, str | None]] = []
    visited: set[tuple[str, str | None]] = set()

    def enqueue(pkg: str, extras: tuple[str, ...]) -> None:
        for state in [(pkg, None), *((pkg, ex) for ex in extras)]:
            if state not in visited:
                visited.add(state)
                queue.append(state)

    for name, extras in [*direct_specs, *optional_specs]:
        enqueue(name, extras)

    while queue:
        cur, extra = queue.pop()
        if cur not in pkgs:
            continue
        for dep, dep_extras in dep_specs(pkg_dep_items(pkgs[cur], extra)):
            if dep not in own_packages or dep == root_norm:
                continue
            if dep != cur:
                edge_sets.setdefault(cur, set()).add(dep)
                runtime.add(dep)
            enqueue(dep, dep_extras)

    docs_only = sorted(docs_direct - runtime)
    docs_extras: dict[str, set[str]] = {}
    for name, extras in docs_specs:
        docs_extras.setdefault(name, set()).update(extras)
    for cur in docs_only:
        if cur not in pkgs:
            continue
        cur_queue: list[str | None] = [None, *docs_extras.get(cur, ())]
        cur_visited: set[str | None] = set(cur_queue)
        ds: set[str] = set()
        while cur_queue:
            extra = cur_queue.pop()
            for dep, dep_extras in dep_specs(pkg_dep_items(pkgs[cur], extra)):
                if dep not in own_packages:
                    continue
                if dep == cur:
                    for ex in dep_extras:
                        if ex not in cur_visited:
                            cur_visited.add(ex)
                            cur_queue.append(ex)
                else:
                    ds.add(dep)
        if ds:
            edge_sets.setdefault(cur, set()).update(ds)

    return {
        "root": root_norm,
        "direct": sorted(direct),
        "optional": sorted(optional),
        "transitive": sorted(runtime - direct - optional),
        "docs": docs_only,
        "edges": {
            k: sorted(v) for k, v in sorted(edge_sets.items()) if k == root_norm or v
        },
    }


def fetch_lock_deps(
    lock_url: str, root_pkg: str, own_packages: set[str]
) -> dict[str, object]:
    """Fetch a uv.lock and extract the dependency subgraph restricted to own_packages."""
    req = urllib.request.Request(lock_url, headers={"User-Agent": "profile-generator"})
    with urllib.request.urlopen(req) as r:
        lock = tomllib.loads(r.read().decode())
    return parse_lock_deps(lock, root_pkg, own_packages)


def resolve_agentpool_cfg(cfg: dict, deps: dict[str, object]) -> dict:
    """Populate the agentpool diagram blocks and validate edges from uv.lock data."""
    ap = dict(cfg["agentpool"])
    # Reuse topic block membership + display order from [ecosystem]
    topic_of: dict[str, str] = {}
    order_of: dict[str, int] = {}
    idx = 0
    for eb in cfg["ecosystem"]["block"]:
        for raw in eb.get("packages", []):
            key = norm_pkg(raw.split(" ")[0])
            topic_of[key] = eb["id"]
            order_of[key] = idx
            idx += 1

    runtime_set = (
        set(deps["direct"]) | set(deps["optional"]) | set(deps["transitive"])  # type: ignore[arg-type]
    )
    docs_set = set(deps["docs"])  # type: ignore[arg-type]
    assigned: set[str] = set()
    blocks: list[dict] = []
    default_block: dict | None = None

    for raw_b in ap["block"]:
        b = dict(raw_b)
        if b.get("hub") or "packages" in b:
            blocks.append(b)
            continue
        if b.get("source") == "docs":
            chosen = sorted(docs_set, key=lambda p: (order_of.get(p, 9999), p))
        else:
            wanted = set(b.get("from_blocks", []))
            chosen = sorted(
                (p for p in runtime_set if topic_of.get(p) in wanted),
                key=lambda p: (order_of.get(p, 9999), p),
            )
            assigned.update(chosen)
        b["packages"] = chosen
        if b.get("default"):
            default_block = b
        blocks.append(b)

    if (leftover := sorted(runtime_set - assigned)) and default_block is not None:
        default_block["packages"] = [*default_block["packages"], *leftover]

    blocks = [b for b in blocks if b.get("hub") or b.get("packages")]
    block_pkgs = {
        b["id"]: {norm_pkg(p) for p in b.get("packages", [])}
        for b in blocks
        if not b.get("hub")
    }
    pkg_edges: dict[str, list[str]] = deps["edges"]  # type: ignore[assignment]
    root_norm = str(deps["root"])

    valid_edges: list[list[str]] = []
    for src, dst in ap.get("edges", []):
        if src not in {b["id"] for b in blocks} or dst not in {b["id"] for b in blocks}:
            continue
        if dst == "hub":
            valid_edges.append([src, dst])
        elif src == "hub":
            hub_deps = set(pkg_edges.get(root_norm, []))
            if hub_deps & block_pkgs.get(dst, set()):
                valid_edges.append([src, dst])
        else:
            src_deps = {d for p in block_pkgs.get(src, set()) for d in pkg_edges.get(p, [])}
            if src_deps & block_pkgs.get(dst, set()):
                valid_edges.append([src, dst])

    total = len(runtime_set | docs_set)
    ap["block"] = blocks
    ap["edges"] = valid_edges
    ap["footer"] = ap["footer"].replace("{count}", str(total))
    return ap


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument(
        "--fetch",
        action="store_true",
        help="refresh data/repos.json and data/agentpool_deps.json first",
    )
    args = ap.parse_args()
    cfg = tomllib.loads(DATA.read_text())
    if args.fetch:
        repos_data = fetch_repos()
        REPOS.write_text(json.dumps(repos_data, indent=2) + "\n")
        own_pkgs = {norm_pkg(str(r["name"])) for r in repos_data} | {
            norm_pkg(p) for p in cfg["agentpool"].get("extra_packages", [])
        }
        ap_deps = fetch_lock_deps(
            cfg["agentpool"]["lock_url"], cfg["agentpool"]["repo"], own_pkgs
        )
        AGENTPOOL_DEPS.write_text(json.dumps(ap_deps, indent=2) + "\n")
    repos = json.loads(REPOS.read_text())
    ap_deps = json.loads(AGENTPOOL_DEPS.read_text())
    stars = {str(r["name"]): int(r["stars"]) for r in repos}
    ASSETS.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        svg = render_timeline(cfg["timeline"], theme)
        (ASSETS / f"timeline-{name}.svg").write_text(svg)
        print(f"timeline-{name}.svg: {len(svg.encode()) / 1024:.1f} KB")
    diagram_cfgs = {
        "ecosystem": cfg["ecosystem"],
        "agentpool": resolve_agentpool_cfg(cfg, ap_deps),
    }
    for diagram_name, dcfg in diagram_cfgs.items():
        mermaid = block_mermaid(dcfg, stars)
        src = ASSETS / f"{diagram_name}.mmd"
        src.write_text(mermaid)
        for theme_name in THEMES:
            out = ASSETS / f"{diagram_name}-{theme_name}.svg"
            render_mermaid(src, out, theme_name, dcfg)
            print(f"{out.name}: {out.stat().st_size / 1024:.1f} KB")
    (ROOT / "README.md").write_text(build_readme(cfg, repos))
    print("README.md")


if __name__ == "__main__":
    main()
