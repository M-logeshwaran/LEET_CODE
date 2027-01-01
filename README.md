<div align="center">

<img src="./assets/lc_hero.svg" alt="LEET_CODE Animated Hero Banner" width="100%" />

# 🧠 LEET_CODE

**A clean, accepted collection of 75 C++ LeetCode solutions — organized by difficulty, tagged by topic, and built for quick interview revision.**

[![Language](https://img.shields.io/badge/Language-C%2B%2B-38bdf8?style=for-the-badge&logo=cplusplus&logoColor=white)](./CODES/README.md)
[![Easy](https://img.shields.io/badge/Easy-50-34d399?style=for-the-badge)](./CODES/Easy/README.md)
[![Medium](https://img.shields.io/badge/Medium-24-fbbf24?style=for-the-badge)](./CODES/Medium/README.md)
[![Hard](https://img.shields.io/badge/Hard-1-f87171?style=for-the-badge)](./CODES/Hard/README.md)

[Quick Start](#-quick-start) • [Difficulty Split](#-difficulty-breakdown) • [Top Topics](#-top-algorithmic-topics) • [Study Flow](#-recommended-study-flow) • [Repository Map](#-repository-map)

</div>

---

## What is this?
A structured archive of **75 accepted LeetCode solutions in C++**. Every `.cpp` file includes a neat metadata header at the top showing the **problem number, title, difficulty, topic tags, status, and direct LeetCode URL** — so you can review patterns quickly without jumping between browser tabs.

## Which folder do I need?
- I want **fundamentals & quick warmups** (`50` problems) → [open `CODES/Easy/`](./CODES/Easy/README.md)
- I want **interview-level patterns** (`24` problems) → [open `CODES/Medium/`](./CODES/Medium/README.md)
- I want the **Hard challenge** (`1` problem) → [open `CODES/Hard/`](./CODES/Hard/README.md)
- I want to **browse all difficulty folders together** → [open `CODES/`](./CODES/README.md)

---

## ⚡ Quick Start

### Get the code
```bash
git clone https://github.com/M-logeshwaran/LEET_CODE.git
cd LEET_CODE
```

> **Note:** Each `.cpp` file contains a LeetCode `class Solution` ready to paste directly into LeetCode's C++ judge (no `main()` driver is included, matching LeetCode's submission format). To test one locally with `g++`, wrap the class with a tiny `#include <bits/stdc++.h>` and `int main()`.

---

## 📊 Difficulty Breakdown

<img src="./assets/lc_difficulty_split.svg" alt="Difficulty Split Cards" width="100%" />

| Folder | Count | Share | Examples |
| :--- | :---: | :---: | :--- |
| [**`CODES/Easy/`**](./CODES/Easy/README.md) | `50` | `66.7%` | Two Sum, Valid Parentheses, Reverse Linked List, Merge Two Sorted Lists |
| [**`CODES/Medium/`**](./CODES/Medium/README.md) | `24` | `32.0%` | Longest Substring, Valid Sudoku, Maximum Subarray, Word Search, Group Anagrams |
| [**`CODES/Hard/`**](./CODES/Hard/README.md) | `1` | `1.3%` | Median of Two Sorted Arrays |

---

## 📈 Top Algorithmic Topics

<img src="./assets/lc_topics_chart.svg" alt="Top 10 LeetCode Tags Bar Chart" width="100%" />

---

## 🧭 Recommended Study Flow

<img src="./assets/lc_study_flow.svg" alt="Recommended DSA Study Roadmap" width="100%" />

---

## 📂 Repository Map

```text
LEET_CODE/
├── README.md                  ← You are here
├── LICENSE                    ← MIT License
├── assets/                    ← 4 fresh animated SVGs ([README](./assets/README.md))
│   ├── lc_hero.svg
│   ├── lc_difficulty_split.svg
│   ├── lc_topics_chart.svg
│   └── lc_study_flow.svg
└── CODES/                     ← All 75 C++ solutions ([README](./CODES/README.md))
    ├── Easy/                  ← 50 accepted Easy solutions ([README](./CODES/Easy/README.md))
    ├── Medium/                ← 24 accepted Medium solutions ([README](./CODES/Medium/README.md))
    └── Hard/                  ← 1 accepted Hard solution ([README](./CODES/Hard/README.md))
```

---

## 🔧 How to Use & Improve It for Yourself

- **Daily interview warmup:** Pick 2 problems from `Easy/` and 1 from `Medium/`, try solving them from scratch on LeetCode, then compare with the C++ file here.
- **Add complexity notes:** Append `// Time: O(...)  Space: O(...)` comments to the top header of each solution while revising.
- **Track multiple approaches:** Keep brute-force and optimal solutions side-by-side inside a file when studying classic optimizations (e.g., Hash Map vs Two Pointers).
- **Run locally:** Add a reusable `test_runner.cpp` template if you want fast offline unit tests with `g++ -std=c++20`.

---

Released under the [MIT License](./LICENSE).
