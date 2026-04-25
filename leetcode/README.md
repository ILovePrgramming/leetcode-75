# LeetCode Top 75 Interview Questions — Python Solutions

Complete solutions with **detailed explanations**, **intuition**, **step-by-step approach**, and **complexity analysis** for every problem.

## Repository Structure

Each category is its own folder with individual `.py` files per problem. Every file includes:
- Problem statement
- Intuition (why this approach works)
- Step-by-step algorithm
- Clean Python solution
- Time & space complexity
- Test cases

```
leetcode/
├── 01_arrays_hashing/          # Hash maps, sets, frequency counting
├── 02_two_pointers/            # Converging & same-direction pointers
├── 03_sliding_window/          # Fixed & variable-size windows
├── 04_stack/                   # Monotonic stacks, matching, evaluation
├── 05_binary_search/           # Search space reduction
├── 06_linked_list/             # Pointer manipulation, fast/slow
├── 07_trees_dfs/               # Recursive & iterative DFS on trees
├── 08_trees_bfs/               # Level-order traversal
├── 09_heap_priority_queue/     # Min/max heaps, top-K, median
├── 10_backtracking/            # Combinations, permutations, constraint search
├── 11_graph_bfs_dfs/           # Grid/graph traversal
├── 12_graph_topological_sort/  # Cycle detection, ordering
├── 13_graph_union_find/        # Disjoint sets, connectivity
├── 14_dp_1d/                   # Single-dimension dynamic programming
├── 15_dp_2d/                   # Multi-dimension DP (grids, strings)
├── 16_greedy/                  # Locally optimal → globally optimal
├── 17_intervals/               # Merge, insert, overlap detection
├── 18_bit_manipulation/        # XOR tricks, bit counting
├── 19_trie/                    # Prefix trees, wildcard search
└── 20_math_matrix/             # Matrix rotation, spiral, in-place ops
```

## Pattern Quick Reference

| Pattern | When to Use | Key Signal |
|---------|-------------|------------|
| Two Pointers | Sorted array, pair finding, palindrome | "sorted", "pair", "triplet" |
| Sliding Window | Subarray/substring with constraint | "contiguous", "at most k", "longest/shortest" |
| Stack | Matching, next-greater, evaluation | Nested structure, "valid parentheses" |
| Binary Search | Sorted data or monotonic condition | "sorted", "minimum that satisfies" |
| BFS/DFS | Tree/graph traversal | "connected", "path", "level" |
| Backtracking | Generate all valid combinations | "all combinations", "permutations" |
| DP | Overlapping subproblems + optimal substructure | "minimum cost", "number of ways" |
| Greedy | Local choice = global optimum | "maximum/minimum with constraint" |
| Union Find | Dynamic connectivity | "connected components", "cycle detection" |
| Heap | Top-K, running median, scheduling | "kth largest", "merge sorted", "schedule" |
| Trie | Prefix matching, word search | "prefix", "dictionary", "autocomplete" |

## How to Run

```bash
cd leetcode/01_arrays_hashing
python 001_two_sum.py
```

Every file is self-contained with test cases at the bottom.
