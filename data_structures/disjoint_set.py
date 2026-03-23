"""
Union-Find (Disjoint Set Union)

Efficiently tracks which elements belong to the same group/set.
Two operations:
- find(x): which set does x belong to? (returns representative)
- union(x, y): merge the sets containing x and y

Optimizations:
1. Path compression: during find(), point every node directly to root
2. Union by rank: attach smaller tree under root of larger tree

With both: nearly O(1) per operation (amortized O(α(n)), where α is
the inverse Ackermann function — effectively constant).

Applications: Kruskal's MST, cycle detection, connected components,
network connectivity, equivalence classes.
"""


class UnionFind:
    """Disjoint Set with path compression and union by rank."""

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.count = n  # Number of disjoint sets

    def find(self, x: int) -> int:
        """
        Find root with path compression.

        Every node on the path to root gets pointed directly to root.
        This flattens the tree, making future queries O(1).
        """
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """
        Merge sets containing x and y. Returns True if they were different sets.

        Union by rank: attach shorter tree under taller tree's root.
        This keeps the tree balanced (height ≤ log n).
        """
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False

        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1

        self.count -= 1
        return True

    def is_connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def num_components(self) -> int:
        return self.count
