<p align="center">
  <img src="./assets/banner.svg" alt="LEET_CODE Animated Banner" width="100%" />
</p>

# LEET_CODE
## Curated C++ Solutions for Data Structures & Algorithms

[![Language](https://img.shields.io/badge/Language-C++17%2F20-00599C.svg?style=flat-square&logo=cplusplus)](https://isocpp.org/)
[![Total Solved](https://img.shields.io/badge/Solved-75_Problems-38BDF8.svg?style=flat-square)](#5-complete-problem-inventory)
[![Easy](https://img.shields.io/badge/Easy-50-10B981.svg?style=flat-square)](./CODES/Easy/README.md)
[![Medium](https://img.shields.io/badge/Medium-24-F59E0B.svg?style=flat-square)](./CODES/Medium/README.md)
[![Hard](https://img.shields.io/badge/Hard-1-EF4444.svg?style=flat-square)](./CODES/Hard/README.md)

---

## Table of Contents
1. [Executive Summary & Objective](#1-executive-summary--objective)
2. [Problem-Solving Taxonomy](#2-problem-solving-taxonomy)
3. [Repository Architecture](#3-repository-architecture)
4. [Algorithmic Pattern Workflow](#4-algorithmic-pattern-workflow)
5. [Complete Problem Inventory](#5-complete-problem-inventory)
6. [Repository Structure](#6-repository-structure)
7. [Folder-Level Documentation](#7-folder-level-documentation)
8. [Local Testing & Compilation Guide](#8-local-testing--compilation-guide)
9. [Status & License](#9-status--license)

---

## 1. Executive Summary & Objective

**LEET_CODE** is a structured archive of **75 C++ solutions** organized strictly by difficulty tier (`Easy`, `Medium`, `Hard`). Each file follows a clean `<number>.<problem-slug>.cpp` naming convention for instant lookup, interview revision, and pattern tracking.

<p align="center">
  <img src="./assets/architecture.svg" alt="LEET_CODE Animated Flow" width="100%" />
</p>

### Difficulty Distribution
- **Easy**: **50** problems (`66%`) — arrays, strings, linked lists, math, hashing, binary search.
- **Medium**: **24** problems (`32%`) — sliding window, two pointers, rotated binary search, backtracking, sorting, greedy, game theory.
- **Hard**: **1** problem (`1%`) — `4. Median of Two Sorted Arrays`.

---

## 2. Problem-Solving Taxonomy

- `[IMPLEMENTED]`: Accepted C++ `Solution` class implementation.
- **Naming Convention**: `<leetcode_id>.<kebab-case-title>.cpp`.
- **Core Patterns Covered**: Two Pointers, Sliding Window, Hash Map / Frequency Counting, Binary Search (Standard & Rotated), Fast & Slow Pointers, Linked List Manipulation, Matrix Traversal, Backtracking, Greedy, Bit Manipulation.

---

## 3. Repository Architecture

```mermaid
flowchart TD
    ROOT["LEET_CODE (75 C++ Solutions)"]
    ROOT --> CODES["CODES/"]
    CODES --> EASY["Easy/ (50 Files)
Arrays · Strings · Hashing · Linked Lists · Math"]
    CODES --> MED["Medium/ (24 Files)
Two Pointers · Sliding Window · Binary Search · Backtracking"]
    CODES --> HARD["Hard/ (1 File)
4. Median of Two Sorted Arrays"]
```

---

## 4. Algorithmic Pattern Workflow

```mermaid
flowchart LR
    P["Read Constraints"] --> TIdentify Pattern
    T -->|"Sorted / Monotonic"| BS["Binary Search O(log n)"]
    T -->|"Subarray / Window"| SW["Sliding Window / Two Pointers O(n)"]
    T -->|"Lookup / Duplicate"| HM["Hash Map / Set O(n)"]
    T -->|"Grid / Combinations"| BT["DFS / Backtracking"]
    BS & SW & HM & BT --> V["Verify Edge Cases & Complexity"]
```

---

## 5. Complete Problem Inventory

### Easy (50 Problems)
| # | Problem | Language | Status |
| :---: | :--- | :---: | :---: |
| `1` | [Two Sum](./CODES/Easy/1.two-sum.cpp) | C++ | `[IMPLEMENTED]` |
| `9` | [Palindrome Number](./CODES/Easy/9.palindrome-number.cpp) | C++ | `[IMPLEMENTED]` |
| `13` | [Roman To Integer](./CODES/Easy/13.roman-to-integer.cpp) | C++ | `[IMPLEMENTED]` |
| `14` | [Longest Common Prefix](./CODES/Easy/14.longest-common-prefix.cpp) | C++ | `[IMPLEMENTED]` |
| `20` | [Valid Parentheses](./CODES/Easy/20.valid-parentheses.cpp) | C++ | `[IMPLEMENTED]` |
| `21` | [Merge Two Sorted Lists](./CODES/Easy/21.merge-two-sorted-lists.cpp) | C++ | `[IMPLEMENTED]` |
| `26` | [Remove Duplicates From Sorted Array](./CODES/Easy/26.remove-duplicates-from-sorted-array.cpp) | C++ | `[IMPLEMENTED]` |
| `27` | [Remove Element](./CODES/Easy/27.remove-element.cpp) | C++ | `[IMPLEMENTED]` |
| `28` | [Find The Index Of The First Occurrence In A String](./CODES/Easy/28.find-the-index-of-the-first-occurrence-in-a-string.cpp) | C++ | `[IMPLEMENTED]` |
| `35` | [Search Insert Position](./CODES/Easy/35.search-insert-position.cpp) | C++ | `[IMPLEMENTED]` |
| `58` | [Length Of Last Word](./CODES/Easy/58.length-of-last-word.cpp) | C++ | `[IMPLEMENTED]` |
| `66` | [Plus One](./CODES/Easy/66.plus-one.cpp) | C++ | `[IMPLEMENTED]` |
| `69` | [Sqrtx](./CODES/Easy/69.sqrtx.cpp) | C++ | `[IMPLEMENTED]` |
| `83` | [Remove Duplicates From Sorted List](./CODES/Easy/83.remove-duplicates-from-sorted-list.cpp) | C++ | `[IMPLEMENTED]` |
| `88` | [Merge Sorted Array](./CODES/Easy/88.merge-sorted-array.cpp) | C++ | `[IMPLEMENTED]` |
| `121` | [Best Time To Buy And Sell Stock](./CODES/Easy/121.best-time-to-buy-and-sell-stock.cpp) | C++ | `[IMPLEMENTED]` |
| `125` | [Valid Palindrome](./CODES/Easy/125.valid-palindrome.cpp) | C++ | `[IMPLEMENTED]` |
| `160` | [Intersection Of Two Linked Lists](./CODES/Easy/160.intersection-of-two-linked-lists.cpp) | C++ | `[IMPLEMENTED]` |
| `169` | [Majority Element](./CODES/Easy/169.majority-element.cpp) | C++ | `[IMPLEMENTED]` |
| `202` | [Happy Number](./CODES/Easy/202.happy-number.cpp) | C++ | `[IMPLEMENTED]` |
| `206` | [Reverse Linked List](./CODES/Easy/206.reverse-linked-list.cpp) | C++ | `[IMPLEMENTED]` |
| `217` | [Contains Duplicate](./CODES/Easy/217.contains-duplicate.cpp) | C++ | `[IMPLEMENTED]` |
| `231` | [Power Of Two](./CODES/Easy/231.power-of-two.cpp) | C++ | `[IMPLEMENTED]` |
| `234` | [Palindrome Linked List](./CODES/Easy/234.palindrome-linked-list.cpp) | C++ | `[IMPLEMENTED]` |
| `242` | [Valid Anagram](./CODES/Easy/242.valid-anagram.cpp) | C++ | `[IMPLEMENTED]` |
| `283` | [Move Zeroes](./CODES/Easy/283.move-zeroes.cpp) | C++ | `[IMPLEMENTED]` |
| `290` | [Word Pattern](./CODES/Easy/290.word-pattern.cpp) | C++ | `[IMPLEMENTED]` |
| `344` | [Reverse String](./CODES/Easy/344.reverse-string.cpp) | C++ | `[IMPLEMENTED]` |
| `345` | [Reverse Vowels Of A String](./CODES/Easy/345.reverse-vowels-of-a-string.cpp) | C++ | `[IMPLEMENTED]` |
| `412` | [Fizz Buzz](./CODES/Easy/412.fizz-buzz.cpp) | C++ | `[IMPLEMENTED]` |
| `541` | [Reverse String Ii](./CODES/Easy/541.reverse-string-ii.cpp) | C++ | `[IMPLEMENTED]` |
| `628` | [Maximum Product Of Three Numbers](./CODES/Easy/628.maximum-product-of-three-numbers.cpp) | C++ | `[IMPLEMENTED]` |
| `724` | [Find Pivot Index](./CODES/Easy/724.find-pivot-index.cpp) | C++ | `[IMPLEMENTED]` |
| `792` | [Binary Search](./CODES/Easy/792.binary-search.cpp) | C++ | `[IMPLEMENTED]` |
| `898` | [Transpose Matrix](./CODES/Easy/898.transpose-matrix.cpp) | C++ | `[IMPLEMENTED]` |
| `908` | [Middle Of The Linked List](./CODES/Easy/908.middle-of-the-linked-list.cpp) | C++ | `[IMPLEMENTED]` |
| `1013` | [Fibonacci Number](./CODES/Easy/1013.fibonacci-number.cpp) | C++ | `[IMPLEMENTED]` |
| `1019` | [Squares Of A Sorted Array](./CODES/Easy/1019.squares-of-a-sorted-array.cpp) | C++ | `[IMPLEMENTED]` |
| `1128` | [Remove All Adjacent Duplicates In String](./CODES/Easy/1128.remove-all-adjacent-duplicates-in-string.cpp) | C++ | `[IMPLEMENTED]` |
| `1168` | [Duplicate Zeros](./CODES/Easy/1168.duplicate-zeros.cpp) | C++ | `[IMPLEMENTED]` |
| `1411` | [Convert Binary Number In A Linked List To Integer](./CODES/Easy/1411.convert-binary-number-in-a-linked-list-to-integer.cpp) | C++ | `[IMPLEMENTED]` |
| `1421` | [Find Numbers With Even Number Of Digits](./CODES/Easy/1421.find-numbers-with-even-number-of-digits.cpp) | C++ | `[IMPLEMENTED]` |
| `1574` | [Maximum Product Of Two Elements In An Array](./CODES/Easy/1574.maximum-product-of-two-elements-in-an-array.cpp) | C++ | `[IMPLEMENTED]` |
| `1894` | [Merge Strings Alternately](./CODES/Easy/1894.merge-strings-alternately.cpp) | C++ | `[IMPLEMENTED]` |
| `2083` | [Three Divisors](./CODES/Easy/2083.three-divisors.cpp) | C++ | `[IMPLEMENTED]` |
| `2491` | [Smallest Even Multiple](./CODES/Easy/2491.smallest-even-multiple.cpp) | C++ | `[IMPLEMENTED]` |
| `2556` | [Convert The Temperature](./CODES/Easy/2556.convert-the-temperature.cpp) | C++ | `[IMPLEMENTED]` |
| `2575` | [Minimum Cuts To Divide A Circle](./CODES/Easy/2575.minimum-cuts-to-divide-a-circle.cpp) | C++ | `[IMPLEMENTED]` |
| `3275` | [Minimum Number Of Pushes To Type Word I](./CODES/Easy/3275.minimum-number-of-pushes-to-type-word-i.cpp) | C++ | `[IMPLEMENTED]` |
| `4107` | [Find Missing Elements](./CODES/Easy/4107.find-missing-elements.cpp) | C++ | `[IMPLEMENTED]` |

### Medium (24 Problems)
| # | Problem | Language | Status |
| :---: | :--- | :---: | :---: |
| `2` | [Add Two Numbers](./CODES/Medium/2.add-two-numbers.cpp) | C++ | `[IMPLEMENTED]` |
| `3` | [Longest Substring Without Repeating Characters](./CODES/Medium/3.longest-substring-without-repeating-characters.cpp) | C++ | `[IMPLEMENTED]` |
| `6` | [Zigzag Conversion](./CODES/Medium/6.zigzag-conversion.cpp) | C++ | `[IMPLEMENTED]` |
| `7` | [Reverse Integer](./CODES/Medium/7.reverse-integer.cpp) | C++ | `[IMPLEMENTED]` |
| `11` | [Container With Most Water](./CODES/Medium/11.container-with-most-water.cpp) | C++ | `[IMPLEMENTED]` |
| `33` | [Search In Rotated Sorted Array](./CODES/Medium/33.search-in-rotated-sorted-array.cpp) | C++ | `[IMPLEMENTED]` |
| `34` | [Find First And Last Position Of Element In Sorted Array](./CODES/Medium/34.find-first-and-last-position-of-element-in-sorted-array.cpp) | C++ | `[IMPLEMENTED]` |
| `36` | [Valid Sudoku](./CODES/Medium/36.valid-sudoku.cpp) | C++ | `[IMPLEMENTED]` |
| `38` | [Count And Say](./CODES/Medium/38.count-and-say.cpp) | C++ | `[IMPLEMENTED]` |
| `49` | [Group Anagrams](./CODES/Medium/49.group-anagrams.cpp) | C++ | `[IMPLEMENTED]` |
| `50` | [Powx N](./CODES/Medium/50.powx-n.cpp) | C++ | `[IMPLEMENTED]` |
| `53` | [Maximum Subarray](./CODES/Medium/53.maximum-subarray.cpp) | C++ | `[IMPLEMENTED]` |
| `61` | [Rotate List](./CODES/Medium/61.rotate-list.cpp) | C++ | `[IMPLEMENTED]` |
| `75` | [Sort Colors](./CODES/Medium/75.sort-colors.cpp) | C++ | `[IMPLEMENTED]` |
| `79` | [Word Search](./CODES/Medium/79.word-search.cpp) | C++ | `[IMPLEMENTED]` |
| `151` | [Reverse Words In A String](./CODES/Medium/151.reverse-words-in-a-string.cpp) | C++ | `[IMPLEMENTED]` |
| `162` | [Find Peak Element](./CODES/Medium/162.find-peak-element.cpp) | C++ | `[IMPLEMENTED]` |
| `237` | [Delete Node In A Linked List](./CODES/Medium/237.delete-node-in-a-linked-list.cpp) | C++ | `[IMPLEMENTED]` |
| `442` | [Find All Duplicates In An Array](./CODES/Medium/442.find-all-duplicates-in-an-array.cpp) | C++ | `[IMPLEMENTED]` |
| `486` | [Predict The Winner](./CODES/Medium/486.predict-the-winner.cpp) | C++ | `[IMPLEMENTED]` |
| `909` | [Stone Game](./CODES/Medium/909.stone-game.cpp) | C++ | `[IMPLEMENTED]` |
| `3276` | [Minimum Number Of Pushes To Type Word Ii](./CODES/Medium/3276.minimum-number-of-pushes-to-type-word-ii.cpp) | C++ | `[IMPLEMENTED]` |
| `3337` | [Count Substrings Starting And Ending With Given Character](./CODES/Medium/3337.count-substrings-starting-and-ending-with-given-character.cpp) | C++ | `[IMPLEMENTED]` |
| `3812` | [Smallest Palindromic Rearrangement I](./CODES/Medium/3812.smallest-palindromic-rearrangement-i.cpp) | C++ | `[IMPLEMENTED]` |

### Hard (1 Problem)
| # | Problem | Language | Status |
| :---: | :--- | :---: | :---: |
| `4` | [Median Of Two Sorted Arrays](./CODES/Hard/4.median-of-two-sorted-arrays.cpp) | C++ | `[IMPLEMENTED]` |

---

## 6. Repository Structure

```text
LEET_CODE/
├── README.md                    # Master index & difficulty analytics
├── assets/
│   ├── banner.svg               # Animated UI hero banner
│   └── architecture.svg         # Animated workflow diagram
└── CODES/
    ├── README.md                # CODES directory overview
    ├── Easy/                    # 50 Easy C++ solutions + README.md
    ├── Medium/                  # 24 Medium C++ solutions + README.md
    └── Hard/                    # 1 Hard C++ solution + README.md
```

---

## 7. Folder-Level Documentation
- [`CODES/README.md`](./CODES/README.md) — Overview of all difficulty tiers.
- [`CODES/Easy/README.md`](./CODES/Easy/README.md) — Detailed list of all 50 Easy problems.
- [`CODES/Medium/README.md`](./CODES/Medium/README.md) — Detailed list of all 24 Medium problems.
- [`CODES/Hard/README.md`](./CODES/Hard/README.md) — Detailed overview of Hard problems.

---

## 8. Local Testing & Compilation Guide
Each `.cpp` file contains a LeetCode `class Solution` definition. To test locally on Linux/macOS/Windows with GCC:
```bash
# Wrap the desired solution with a minimal main() driver in a scratch file
g++ -std=c++17 -O2 -Wall test_driver.cpp -o test_driver && ./test_driver
```

---

## 9. Status & License
> [!NOTE]
> Maintained by **M-logeshwaran** as an ongoing competitive programming and technical interview preparation archive.
