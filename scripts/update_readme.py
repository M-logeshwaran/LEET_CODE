#!/usr/bin/env python3
"""Automatically updates LEET_CODE READMEs and animated SVG charts from CODES/**/*.cpp.

Zero third-party dependencies (pure Python 3 stdlib).
Run locally or automatically via .github/workflows/update-readme.yml.
"""

from collections import Counter
import math
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODES_DIR = ROOT / "CODES"
ASSETS_DIR = ROOT / "assets"
FOLDERS = ("Easy", "Medium", "Hard")


def parse_cpp(path: Path, folder: str) -> dict:
    txt = path.read_text(encoding="utf-8", errors="replace")
    lines = len(txt.splitlines())

    def grab(pat: str) -> str:
        m = re.search(pat, txt, re.M)
        return m.group(1).strip() if m else ""

    title = grab(r"^//\s*LeetCode\s+(.*)")
    tags_raw = grab(r"^//\s*Tags:\s*(.*)")
    url = grab(r"^//\s*URL:\s*(.*)")

    # Fallback cleanly from filename (e.g. "100.same-tree.cpp")
    m_fn = re.match(r"^(\d+)\.(.+)\.cpp$", path.name)
    if m_fn:
        num = int(m_fn.group(1))
        slug = m_fn.group(2)
        if not title:
            nice = " ".join(w.capitalize() for w in slug.split("-"))
            title = f"{num}. {nice}"
        if not url:
            url = f"https://leetcode.com/problems/{slug}/"
    else:
        num = 999999
        if not title:
            title = path.stem

    tags = [t.strip() for t in tags_raw.split(",") if t.strip()]
    return {
        "num": num,
        "file": path.name,
        "folder": folder,
        "title": title,
        "tags": tags,
        "url": url,
        "lines": lines,
    }


def make_table(items: list[dict]) -> str:
    rows = ["| # | Problem | Tags | Lines | Solution |", "| :-: | :--- | :--- | :-: | :---: |"]
    for p in items:
        m = re.match(r"^(\d+)\.\s*(.*)$", p["title"])
        num = m.group(1) if m else "?"
        name = m.group(2) if m else p["title"]
        problem_cell = f"[{name}]({p['url']})" if p["url"] else name
        tags_cell = ", ".join(p["tags"]) if p["tags"] else "—"
        rows.append(f"| {num} | {problem_cell} | {tags_cell} | {p['lines']} | [`{p['file']}`](./{p['file']}) |")
    return "\n".join(rows)


def pct(part: int, total: int) -> float:
    return (part / total * 100.0) if total else 0.0


def plural(n: int, word: str, plural_word: str | None = None) -> str:
    return f"{n} {word}" if n == 1 else f"{n} {plural_word or word + 's'}"


def build_hero_svg(easy: int, med: int, hard: int) -> str:
    total = easy + med + hard
    circ = 2 * math.pi * 92  # ~578.05
    e_len = (easy / total * circ) if total else 0
    m_len = (med / total * circ) if total else 0
    h_len = max((hard / total * circ), 8 if hard > 0 else 0) if total else 0
    m_off = -e_len
    h_off = -(e_len + m_len)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-label="LEET_CODE animated C++ solutions hero banner">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0d1117"/>
      <stop offset="55%" stop-color="#131922"/>
      <stop offset="100%" stop-color="#1a170c"/>
    </linearGradient>
    <linearGradient id="tg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#34d399"/>
      <stop offset="52%" stop-color="#fbbf24"/>
      <stop offset="100%" stop-color="#f87171"/>
    </linearGradient>
    <style>
      .t {{ font-family: 'Segoe UI', system-ui, sans-serif; }}
      .c {{ font-family: 'Cascadia Code', Consolas, monospace; }}
    </style>
  </defs>

  <rect width="1200" height="320" rx="20" fill="url(#bg)" stroke="#30363d" stroke-width="1.4"/>

  <rect x="60" y="44" width="246" height="28" rx="14" fill="#161b22" stroke="#30363d"/>
  <circle cx="78" cy="58" r="5" fill="#34d399">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/>
  </circle>
  <text x="92" y="62" class="c" font-size="11.5" fill="#cbd5e1">C++ DSA • AUTO-UPDATED</text>

  <text x="60" y="130" class="t" font-size="56" font-weight="800" fill="url(#tg)" letter-spacing="1.5">LEET_CODE</text>
  <text x="60" y="170" class="t" font-size="20" fill="#e2e8f0" font-weight="500">{total} Accepted C++ Solutions — organized by difficulty &amp; topic</text>
  <text x="60" y="200" class="t" font-size="14.5" fill="#94a3b8">Clean metadata headers • Direct LeetCode links • Auto-synced via GitHub Actions</text>

  <g transform="translate(60, 236)">
    <rect width="166" height="46" rx="10" fill="#0d261f" stroke="#34d399" stroke-width="1.3"/>
    <text x="16" y="21" class="t" font-size="14" font-weight="700" fill="#d1fae5">{easy} Easy</text>
    <text x="16" y="37" class="c" font-size="10.5" fill="#6ee7b7">{pct(easy, total):.1f}% of repo</text>

    <rect x="182" width="166" height="46" rx="10" fill="#261f0b" stroke="#fbbf24" stroke-width="1.3"/>
    <text x="198" y="21" class="t" font-size="14" font-weight="700" fill="#fef3c7">{med} Medium</text>
    <text x="198" y="37" class="c" font-size="10.5" fill="#fde68a">{pct(med, total):.1f}% of repo</text>

    <rect x="364" width="154" height="46" rx="10" fill="#2a1316" stroke="#f87171" stroke-width="1.3"/>
    <text x="380" y="21" class="t" font-size="14" font-weight="700" fill="#fee2e2">{hard} Hard</text>
    <text x="380" y="37" class="c" font-size="10.5" fill="#fca5a5">{pct(hard, total):.1f}% of repo</text>
  </g>

  <g transform="translate(970, 160)">
    <circle cx="0" cy="0" r="92" fill="none" stroke="#21262d" stroke-width="18"/>
    <circle cx="0" cy="0" r="92" fill="none" stroke="#34d399" stroke-width="18" stroke-dasharray="{e_len:.1f} {circ:.1f}" transform="rotate(-90)">
      <animate attributeName="stroke-dasharray" from="0 {circ:.1f}" to="{e_len:.1f} {circ:.1f}" dur="1.2s" fill="freeze"/>
    </circle>
    <circle cx="0" cy="0" r="92" fill="none" stroke="#fbbf24" stroke-width="18" stroke-dasharray="{m_len:.1f} {circ:.1f}" stroke-dashoffset="{m_off:.1f}" transform="rotate(-90)">
      <animate attributeName="stroke-dasharray" from="0 {circ:.1f}" to="{m_len:.1f} {circ:.1f}" dur="1.2s" begin="0.3s" fill="freeze"/>
    </circle>
    <circle cx="0" cy="0" r="92" fill="none" stroke="#f87171" stroke-width="18" stroke-dasharray="{h_len:.1f} {circ:.1f}" stroke-dashoffset="{h_off:.1f}" transform="rotate(-90)"/>
    <text x="0" y="-4" text-anchor="middle" class="t" font-size="44" font-weight="800" fill="#f8fafc">{total}</text>
    <text x="0" y="22" text-anchor="middle" class="c" font-size="12" fill="#94a3b8">SOLVED (C++)</text>
  </g>
</svg>
'''


def build_split_svg(easy: int, med: int, hard: int) -> str:
    total = easy + med + hard
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 190" width="1120" height="190" role="img" aria-label="Difficulty split cards for Easy, Medium, and Hard">
  <defs>
    <style>
      .t {{ font-family: 'Segoe UI', system-ui, sans-serif; }}
      .c {{ font-family: 'Cascadia Code', Consolas, monospace; }}
    </style>
  </defs>
  <rect width="1120" height="190" rx="16" fill="#0d1117" stroke="#30363d" stroke-width="1.4"/>

  <g transform="translate(26, 26)">
    <rect width="340" height="138" rx="12" fill="#0d261f" stroke="#34d399" stroke-width="1.5"/>
    <text x="20" y="34" class="c" font-size="12" fill="#6ee7b7" font-weight="700">CODES/Easy/</text>
    <text x="20" y="76" class="t" font-size="40" font-weight="800" fill="#d1fae5">{easy}</text>
    <text x="98" y="72" class="t" font-size="15" fill="#6ee7b7">{"solution" if easy == 1 else "solutions"} ({pct(easy, total):.1f}%)</text>
    <text x="20" y="106" class="c" font-size="10.5" fill="#a7f3d0">Arrays • Strings • Math • Lists</text>
    <text x="20" y="122" class="c" font-size="10.5" fill="#6ee7b7">Warmups &amp; core patterns</text>
  </g>

  <g transform="translate(390, 26)">
    <rect width="340" height="138" rx="12" fill="#261f0b" stroke="#fbbf24" stroke-width="1.5"/>
    <text x="20" y="34" class="c" font-size="12" fill="#fde68a" font-weight="700">CODES/Medium/</text>
    <text x="20" y="76" class="t" font-size="40" font-weight="800" fill="#fef3c7">{med}</text>
    <text x="98" y="72" class="t" font-size="15" fill="#fde68a">{"solution" if med == 1 else "solutions"} ({pct(med, total):.1f}%)</text>
    <text x="20" y="106" class="c" font-size="10.5" fill="#fef08a">Sliding Window • Binary Search</text>
    <text x="20" y="122" class="c" font-size="10.5" fill="#fde68a">Backtracking • Matrix • DP</text>
  </g>

  <g transform="translate(754, 26)">
    <rect width="340" height="138" rx="12" fill="#2a1316" stroke="#f87171" stroke-width="1.5"/>
    <text x="20" y="34" class="c" font-size="12" fill="#fca5a5" font-weight="700">CODES/Hard/</text>
    <text x="20" y="76" class="t" font-size="40" font-weight="800" fill="#fee2e2">{hard}</text>
    <text x="74" y="72" class="t" font-size="15" fill="#fca5a5">{"solution" if hard == 1 else "solutions"} ({pct(hard, total):.1f}%)</text>
    <text x="20" y="106" class="c" font-size="10.5" fill="#fecaca">Advanced Search &amp; Optimization</text>
    <text x="20" y="122" class="c" font-size="10.5" fill="#fca5a5">Auto-updated on push</text>
  </g>
</svg>
'''


def build_topics_svg(top_tags: list[tuple[str, int]], total: int) -> str:
    colors = [
        ("#34d399", "#6ee7b7"),
        ("#22d3ee", "#67e8f9"),
        ("#38bdf8", "#7dd3fc"),
        ("#60a5fa", "#93c5fd"),
        ("#818cf8", "#a5b4fc"),
        ("#a78bfa", "#c4b5fd"),
        ("#fbbf24", "#fde68a"),
        ("#fb923c", "#fdba74"),
        ("#f472b6", "#f9a8d4"),
        ("#f87171", "#fca5a5"),
    ]
    max_val = max((c for _, c in top_tags), default=1)
    bars = []
    for i, (tag, cnt) in enumerate(top_tags):
        w = max(8, round(cnt / max_val * 760))
        fill, txt_col = colors[i % len(colors)]
        safe_tag = tag.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        bars.append(
            f'    <g transform="translate(0, {i * 25})"><text x="0" y="15" fill="#cbd5e1">{safe_tag}</text>\n'
            f'    <rect x="190" y="3" width="760" height="16" rx="4" fill="#161b22"/>\n'
            f'    <rect x="190" y="3" width="{w}" height="16" rx="4" fill="{fill}">'
            f'<animate attributeName="width" from="0" to="{w}" dur="1.0s" begin="{i * 0.05:.2f}s" fill="freeze"/></rect>\n'
            f'    <text x="{190 + w + 15}" y="15" fill="{txt_col}" font-weight="700">{cnt}</text></g>'
        )
    height = max(140, 90 + len(top_tags) * 25)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 {height}" width="1120" height="{height}" role="img" aria-label="Top 10 LeetCode Tags Bar Chart">
  <defs>
    <style>
      .t {{ font-family: 'Segoe UI', system-ui, sans-serif; }}
      .c {{ font-family: 'Cascadia Code', Consolas, monospace; }}
    </style>
  </defs>
  <rect width="1120" height="{height}" rx="16" fill="#0d1117" stroke="#30363d" stroke-width="1.4"/>
  <text x="30" y="36" class="t" font-size="19" font-weight="700" fill="#f0f6fc">Top {len(top_tags)} Problem Tags Across All {total} Solutions</text>
  <text x="30" y="56" class="t" font-size="12" fill="#8b949e">Auto-computed from // Tags: headers in CODES/**/*.cpp</text>

  <g transform="translate(30, 76)" font-family="Cascadia Code, Consolas, monospace" font-size="12">
{chr(10).join(bars)}
  </g>
</svg>
'''


def main() -> None:
    by_folder: dict[str, list[dict]] = {f: [] for f in FOLDERS}
    for folder in FOLDERS:
        fdir = CODES_DIR / folder
        if not fdir.is_dir():
            continue
        items = [parse_cpp(p, folder) for p in fdir.glob("*.cpp")]
        items.sort(key=lambda r: (r["num"], r["file"].lower()))
        by_folder[folder] = items

    easy = len(by_folder["Easy"])
    med = len(by_folder["Medium"])
    hard = len(by_folder["Hard"])
    total = easy + med + hard

    all_items = by_folder["Easy"] + by_folder["Medium"] + by_folder["Hard"]
    top_tags = Counter(t for p in all_items for t in p["tags"]).most_common(10)

    # Update SVGs
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    (ASSETS_DIR / "lc_hero.svg").write_text(build_hero_svg(easy, med, hard), encoding="utf-8")
    (ASSETS_DIR / "lc_difficulty_split.svg").write_text(build_split_svg(easy, med, hard), encoding="utf-8")
    (ASSETS_DIR / "lc_topics_chart.svg").write_text(build_topics_svg(top_tags, total), encoding="utf-8")

    # Update folder READMEs
    (CODES_DIR / "Easy" / "README.md").write_text(
        f"# 🟢 `CODES/Easy/` — {plural(easy, 'Easy C++ Solution')}\n\n"
        "> **Navigation:** [← Repository Root](../../README.md) • [← `CODES/`](../README.md) • [Medium](../Medium/README.md) • [Hard](../Hard/README.md)\n\n"
        f"**Top tags in Easy:** {', '.join(f'{t} ({c})' for t, c in Counter(t for p in by_folder['Easy'] for t in p['tags']).most_common(8)) or '—'}\n\n"
        f"{make_table(by_folder['Easy'])}\n",
        encoding="utf-8",
    )
    (CODES_DIR / "Medium" / "README.md").write_text(
        f"# 🟡 `CODES/Medium/` — {plural(med, 'Medium C++ Solution')}\n\n"
        "> **Navigation:** [← Repository Root](../../README.md) • [← `CODES/`](../README.md) • [Easy](../Easy/README.md) • [Hard](../Hard/README.md)\n\n"
        f"**Top tags in Medium:** {', '.join(f'{t} ({c})' for t, c in Counter(t for p in by_folder['Medium'] for t in p['tags']).most_common(8)) or '—'}\n\n"
        f"{make_table(by_folder['Medium'])}\n",
        encoding="utf-8",
    )
    (CODES_DIR / "Hard" / "README.md").write_text(
        f"# 🔴 `CODES/Hard/` — {plural(hard, 'Hard C++ Solution')}\n\n"
        "> **Navigation:** [← Repository Root](../../README.md) • [← `CODES/`](../README.md) • [Easy](../Easy/README.md) • [Medium](../Medium/README.md)\n\n"
        f"{make_table(by_folder['Hard'])}\n",
        encoding="utf-8",
    )

    (CODES_DIR / "README.md").write_text(
        f"# 💻 `CODES/` — All {total} C++ LeetCode Solutions\n\n"
        "> **Navigation:** [← Repository Root](../README.md)\n\n"
        "All accepted LeetCode `.cpp` files grouped into three difficulty folders (auto-updated by GitHub Actions whenever you add a `.cpp` file):\n\n"
        "| Folder | Solutions | Focus |\n"
        "| :--- | :---: | :--- |\n"
        f"| [**`Easy/`**](./Easy/README.md) | `{easy}` | Arrays, strings, math, basic two pointers, linked lists & stack |\n"
        f"| [**`Medium/`**](./Medium/README.md) | `{med}` | Sliding window, rotated binary search, backtracking, matrices & Kadane/DP |\n"
        f"| [**`Hard/`**](./Hard/README.md) | `{hard}` | Advanced search & divide-and-conquer classics |\n",
        encoding="utf-8",
    )

    # Update root README.md
    root_md = f"""<div align="center">

<img src="./assets/lc_hero.svg" alt="LEET_CODE Animated Hero Banner" width="100%" />

# 🧠 LEET_CODE

**A clean, accepted collection of {total} C++ LeetCode solutions — auto-updated by GitHub Actions whenever you add a new `.cpp` file.**

[![Language](https://img.shields.io/badge/Language-C%2B%2B-38bdf8?style=for-the-badge&logo=cplusplus&logoColor=white)](./CODES/README.md)
[![Easy](https://img.shields.io/badge/Easy-{easy}-34d399?style=for-the-badge)](./CODES/Easy/README.md)
[![Medium](https://img.shields.io/badge/Medium-{med}-fbbf24?style=for-the-badge)](./CODES/Medium/README.md)
[![Hard](https://img.shields.io/badge/Hard-{hard}-f87171?style=for-the-badge)](./CODES/Hard/README.md)

[Quick Start](#-quick-start) • [Difficulty Split](#-difficulty-breakdown) • [Top Topics](#-top-algorithmic-topics) • [Study Flow](#-recommended-study-flow) • [Auto-Update](#-auto-updating-readmes) • [Repository Map](#-repository-map)

</div>

---

## What is this?
A structured archive of **{total} accepted LeetCode solutions in C++**. Drop any new `.cpp` file into `CODES/Easy/`, `CODES/Medium/`, or `CODES/Hard/` and push to `main` — GitHub Actions automatically updates every README table, count, badge, and animated SVG chart!

## Which folder do I need?
- I want **fundamentals & quick warmups** (`{plural(easy, 'problem')}`) → [open `CODES/Easy/`](./CODES/Easy/README.md)
- I want **interview-level patterns** (`{plural(med, 'problem')}`) → [open `CODES/Medium/`](./CODES/Medium/README.md)
- I want **Hard challenges** (`{plural(hard, 'problem')}`) → [open `CODES/Hard/`](./CODES/Hard/README.md)
- I want to **browse all difficulty folders together** → [open `CODES/`](./CODES/README.md)

---

## ⚡ Quick Start

### Get the code
```bash
git clone https://github.com/M-logeshwaran/LEET_CODE.git
cd LEET_CODE
```

> **Note:** Each `.cpp` file contains a LeetCode `class Solution` ready to paste directly into LeetCode's C++ judge (no `main()` driver is included).

---

## 📊 Difficulty Breakdown

<img src="./assets/lc_difficulty_split.svg" alt="Difficulty Split Cards" width="100%" />

| Folder | Count | Share |
| :--- | :---: | :---: |
| [**`CODES/Easy/`**](./CODES/Easy/README.md) | `{easy}` | `{pct(easy, total):.1f}%` |
| [**`CODES/Medium/`**](./CODES/Medium/README.md) | `{med}` | `{pct(med, total):.1f}%` |
| [**`CODES/Hard/`**](./CODES/Hard/README.md) | `{hard}` | `{pct(hard, total):.1f}%` |

---

## 📈 Top Algorithmic Topics

<img src="./assets/lc_topics_chart.svg" alt="Top 10 LeetCode Tags Bar Chart" width="100%" />

---

## 🧭 Recommended Study Flow

<img src="./assets/lc_study_flow.svg" alt="Recommended DSA Study Roadmap" width="100%" />

---

## 🔄 Auto-Updating READMEs

Whenever you push a new `.cpp` file into `CODES/Easy/`, `CODES/Medium/`, or `CODES/Hard/`:

1. [`.github/workflows/update-readme.yml`](./.github/workflows/update-readme.yml) runs automatically.
2. [`scripts/update_readme.py`](./scripts/README.md) scans all `.cpp` files (reading `// LeetCode`, `// Tags:`, and `// URL:` headers, or falling back gracefully to the filename like `100.same-tree.cpp`).
3. It regenerates all counts, problem tables, badges, and the 3 dynamic SVG charts (`lc_hero.svg`, `lc_difficulty_split.svg`, `lc_topics_chart.svg`).
4. The workflow commits only when something changed (using `[skip ci]` to prevent loops).

*(You can also trigger it manually from **Actions → Update READMEs & Charts → Run workflow**, or run `python3 scripts/update_readme.py` locally!)*

---

## 📂 Repository Map

```text
LEET_CODE/
├── README.md                              ← You are here (auto-updated)
├── LICENSE                                ← MIT License
├── .github/workflows/update-readme.yml    ← GitHub Actions auto-updater
├── scripts/                               ← Updater script ([README](./scripts/README.md))
│   └── update_readme.py
├── assets/                                ← 4 animated SVGs (3 auto-updated) ([README](./assets/README.md))
│   ├── lc_hero.svg
│   ├── lc_difficulty_split.svg
│   ├── lc_topics_chart.svg
│   └── lc_study_flow.svg
└── CODES/                                 ← All {plural(total, 'C++ solution')} ([README](./CODES/README.md))
    ├── Easy/                              ← {plural(easy, 'solution')} ([README](./CODES/Easy/README.md))
    ├── Medium/                            ← {plural(med, 'solution')} ([README](./CODES/Medium/README.md))
    └── Hard/                              ← {plural(hard, 'solution')} ([README](./CODES/Hard/README.md))
```

---

The MIT License covers my solution code only. Problem statements belong to LeetCode.

Released under the [MIT License](./LICENSE).
"""
    (ROOT / "README.md").write_text(root_md, encoding="utf-8")
    print(f"Updated READMEs & SVGs: Easy={easy}, Medium={med}, Hard={hard}, Total={total}")


if __name__ == "__main__":
    main()
