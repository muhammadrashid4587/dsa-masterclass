"""
Graph — Adjacency list representation.

Graphs model relationships: social networks, road maps, web pages, dependencies.
Two representations:
- Adjacency matrix: O(V²) space, O(1) edge lookup
- Adjacency list: O(V+E) space, O(degree) edge lookup ← we use this
"""

from collections import defaultdict, deque
from typing import Optional


class Graph:
    """
    Graph with adjacency list. Supports directed/undirected, weighted/unweighted.
    """

    def __init__(self, directed: bool = False):
        self.adj: dict[any, list[tuple]] = defaultdict(list)
        self.directed = directed

    def add_vertex(self, v):
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u, v, weight: float = 1.0):
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))

    def bfs(self, start) -> list:
        """Breadth-First Search — explores level by level. O(V+E)."""
        visited = {start}
        queue = deque([start])
        order = []

        while queue:
            node = queue.popleft()
            order.append(node)
            for neighbor, _ in self.adj[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return order

    def dfs(self, start) -> list:
        """Depth-First Search — explores as deep as possible first. O(V+E)."""
        visited = set()
        order = []

        def _dfs(node):
            visited.add(node)
            order.append(node)
            for neighbor, _ in self.adj[node]:
                if neighbor not in visited:
                    _dfs(neighbor)

        _dfs(start)
        return order

    def dfs_iterative(self, start) -> list:
        """Iterative DFS using explicit stack."""
        visited = set()
        stack = [start]
        order = []

        while stack:
            node = stack.pop()
            if node in visited:
                continue
            visited.add(node)
            order.append(node)
            for neighbor, _ in reversed(self.adj[node]):
                if neighbor not in visited:
                    stack.append(neighbor)

        return order

    def has_cycle_directed(self) -> bool:
        """Detect cycle in directed graph using DFS coloring. O(V+E)."""
        WHITE, GRAY, BLACK = 0, 1, 2
        color = {v: WHITE for v in self.adj}

        def _dfs(node) -> bool:
            color[node] = GRAY
            for neighbor, _ in self.adj[node]:
                if color.get(neighbor, WHITE) == GRAY:
                    return True
                if color.get(neighbor, WHITE) == WHITE and _dfs(neighbor):
                    return True
            color[node] = BLACK
            return False

        return any(color[v] == WHITE and _dfs(v) for v in self.adj)

    def topological_sort(self) -> list:
        """
        Kahn's algorithm — BFS-based topological sort.
        Only works on DAGs (directed acyclic graphs).

        Applications: build systems, task scheduling, course prerequisites.
        """
        in_degree = defaultdict(int)
        for u in self.adj:
            for v, _ in self.adj[u]:
                in_degree[v] += 1

        queue = deque([v for v in self.adj if in_degree[v] == 0])
        order = []

        while queue:
            node = queue.popleft()
            order.append(node)
            for neighbor, _ in self.adj[node]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)

        if len(order) != len(self.adj):
            raise ValueError("Graph has a cycle — topological sort impossible")
        return order

    def connected_components(self) -> list[list]:
        """Find all connected components (undirected graph)."""
        visited = set()
        components = []

        for v in self.adj:
            if v not in visited:
                component = self.bfs(v)
                visited.update(component)
                components.append(component)

        return components

    def is_bipartite(self) -> bool:
        """Check if graph is 2-colorable (bipartite). O(V+E)."""
        color = {}
        for start in self.adj:
            if start in color:
                continue
            queue = deque([start])
            color[start] = 0
            while queue:
                node = queue.popleft()
                for neighbor, _ in self.adj[node]:
                    if neighbor not in color:
                        color[neighbor] = 1 - color[node]
                        queue.append(neighbor)
                    elif color[neighbor] == color[node]:
                        return False
        return True
