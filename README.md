# DSA Masterclass

Every major data structure and algorithm implemented from scratch in Python with detailed explanations and complexity analysis.

## Complexity Cheat Sheet

| Data Structure | Access | Search | Insert | Delete |
|---------------|--------|--------|--------|--------|
| Array | O(1) | O(n) | O(n) | O(n) |
| Linked List | O(n) | O(n) | O(1) | O(1) |
| Hash Table | - | O(1)* | O(1)* | O(1)* |
| BST | O(log n)* | O(log n)* | O(log n)* | O(log n)* |
| AVL Tree | O(log n) | O(log n) | O(log n) | O(log n) |
| Heap | - | O(n) | O(log n) | O(log n) |

| Sorting | Best | Average | Worst | Space | Stable |
|---------|------|---------|-------|-------|--------|
| Bubble | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| Heap | O(n log n) | O(n log n) | O(n log n) | O(1) | No |
| Counting | O(n+k) | O(n+k) | O(n+k) | O(k) | Yes |

## Project Structure

```
dsa-masterclass/
├── data_structures/
│   ├── linked_list.py      # Singly & Doubly linked lists
│   ├── stack_queue.py       # Stack, Queue, Deque, Priority Queue
│   ├── binary_tree.py       # BST with traversals
│   ├── avl_tree.py          # Self-balancing BST
│   ├── trie.py              # Prefix tree
│   ├── graph.py             # Adjacency list graph
│   ├── disjoint_set.py      # Union-Find
│   ├── heap.py              # Min/Max heap
│   └── segment_tree.py      # Range queries
├── algorithms/
│   ├── sorting.py           # 8 sorting algorithms
│   ├── searching.py         # Binary, interpolation, exponential search
│   ├── graph_algorithms.py  # Dijkstra, Bellman-Ford, MST, A*
│   ├── dynamic_programming.py  # Classic DP problems
│   ├── backtracking.py      # N-Queens, Sudoku, permutations
│   └── string_algorithms.py # KMP, Rabin-Karp, Z-algorithm
├── tests/
├── benchmarks/
└── README.md
```

## Quick Start

```bash
pip install -r requirements.txt
pytest tests/
python benchmarks/benchmark_sorting.py
```

## References

- CLRS: Introduction to Algorithms (Cormen, Leiserson, Rivest, Stein)
- The Algorithm Design Manual (Steven Skiena)
