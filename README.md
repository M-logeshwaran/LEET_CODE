<div align="center">

<img src="./assets/lc_hero.svg" alt="LEET_CODE Animated Hero Banner" width="100%" />

# 🧠 LEET_CODE

**A clean, accepted collection of 75 C++ LeetCode solutions — auto-updated by GitHub Actions whenever you add a new `.cpp` file.**

[![Language](https://img.shields.io/badge/Language-C%2B%2B-38bdf8?style=for-the-badge&logo=cplusplus&logoColor=white)](./CODES/README.md)
[![Easy](https://img.shields.io/badge/Easy-50-34d399?style=for-the-badge)](./CODES/Easy/README.md)
[![Medium](https://img.shields.io/badge/Medium-24-fbbf24?style=for-the-badge)](./CODES/Medium/README.md)
[![Hard](https://img.shields.io/badge/Hard-1-f87171?style=for-the-badge)](./CODES/Hard/README.md)

[Quick Start](#-quick-start) • [Difficulty Split](#-difficulty-breakdown) • [Top Topics](#-top-algorithmic-topics) • [Study Flow](#-recommended-study-flow) • [Auto-Update](#-auto-updating-readmes) • [Repository Map](#-repository-map)

</div>

---

## What is this?
A structured archive of **75 accepted LeetCode solutions in C++**. Drop any new `.cpp` file into `CODES/Easy/`, `CODES/Medium/`, or `CODES/Hard/` and push to `main` — GitHub Actions automatically updates every README table, count, badge, and animated SVG chart!

## Which folder do I need?
- I want **fundamentals & quick warmups** (`50 problems`) → [open `CODES/Easy/`](./CODES/Easy/README.md)
- I want **interview-level patterns** (`24 problems`) → [open `CODES/Medium/`](./CODES/Medium/README.md)
- I want **Hard challenges** (`1 problem`) → [open `CODES/Hard/`](./CODES/Hard/README.md)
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
| [**`CODES/Easy/`**](./CODES/Easy/README.md) | `50` | `66.7%` |
| [**`CODES/Medium/`**](./CODES/Medium/README.md) | `24` | `32.0%` |
| [**`CODES/Hard/`**](./CODES/Hard/README.md) | `1` | `1.3%` |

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
└── CODES/                                 ← All 75 C++ solutions ([README](./CODES/README.md))
    ├── Easy/                              ← 50 solutions ([README](./CODES/Easy/README.md))
    ├── Medium/                            ← 24 solutions ([README](./CODES/Medium/README.md))
    └── Hard/                              ← 1 solution ([README](./CODES/Hard/README.md))
```

---

The MIT License covers my solution code only. Problem statements belong to LeetCode.

Released under the [MIT License](./LICENSE).
