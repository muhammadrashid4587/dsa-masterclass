"""
Graph Algorithms — Shortest paths, minimum spanning trees, and pathfinding.
"""

import heapq
from collections import defaultdict
from data_structures.disjoint_set import UnionFind


def dijkstra(graph: dict, start) -> dict:
    """
    Dijkstra's Shortest Path — O((V+E) log V) with min-heap.

    Finds shortest path from start to ALL other vertices.
    REQUIREMENT: no negative edge weights.

    Greedy approach: always process the closest unvisited vertex.
    """
    dist = {start: 0}
    heap = [(0, start)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist.get(u, float("inf")):
            continue
        for v, w in graph.get(u, []):
            new_dist = d + w
            if new_dist < dist.get(v, float("inf")):
                dist[v] = new_dist
                heapq.heappush(heap, (new_dist, v))

    return dist


def bellman_ford(graph: dict, vertices: list, start) -> tuple[dict, bool]:
    """
    Bellman-Ford — O(V·E). Handles NEGATIVE weights.

    Relax all edges V-1 times. If any edge can still be relaxed
    after V-1 iterations → negative cycle exists.

    Returns: (distances, has_negative_cycle)
    """
    dist = {v: float("inf") for v in vertices}
    dist[start] = 0

    edges = []
    for u in graph:
        for v, w in graph[u]:
            edges.append((u, v, w))

    for _ in range(len(vertices) - 1):
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    # Check for negative cycles
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            return dist, True

    return dist, False


def floyd_warshall(vertices: list, edges: list) -> list[list[float]]:
    """
    Floyd-Warshall — O(V³). All-pairs shortest paths.

    DP: dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    for every intermediate vertex k.
    """
    n = len(vertices)
    idx = {v: i for i, v in enumerate(vertices)}
    dist = [[float("inf")] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        dist[idx[u]][idx[v]] = w

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


def kruskal_mst(vertices: list, edges: list) -> list[tuple]:
    """
    Kruskal's MST — O(E log E). Sort edges, add if no cycle.

    Uses Union-Find to efficiently detect cycles.
    Greedy: always pick the cheapest edge that doesn't create a cycle.
    """
    edges_sorted = sorted(edges, key=lambda e: e[2])
    idx = {v: i for i, v in enumerate(vertices)}
    uf = UnionFind(len(vertices))
    mst = []

    for u, v, w in edges_sorted:
        if uf.union(idx[u], idx[v]):
            mst.append((u, v, w))
        if len(mst) == len(vertices) - 1:
            break

    return mst


def prim_mst(graph: dict, start) -> list[tuple]:
    """
    Prim's MST — O((V+E) log V). Grow tree one vertex at a time.

    Start from any vertex, always add the cheapest edge connecting
    the tree to a non-tree vertex.
    """
    visited = {start}
    edges = [(w, start, v) for v, w in graph.get(start, [])]
    heapq.heapify(edges)
    mst = []

    while edges:
        w, u, v = heapq.heappop(edges)
        if v in visited:
            continue
        visited.add(v)
        mst.append((u, v, w))
        for next_v, next_w in graph.get(v, []):
            if next_v not in visited:
                heapq.heappush(edges, (next_w, v, next_v))

    return mst


def a_star(graph: dict, start, goal, heuristic: dict) -> tuple[list, float]:
    """
    A* Search — O((V+E) log V). Dijkstra + heuristic guidance.

    f(n) = g(n) + h(n)
    g(n): actual cost from start to n
    h(n): estimated cost from n to goal (must be admissible: never overestimates)

    A* is optimal if h is admissible and consistent.
    """
    open_set = [(heuristic.get(start, 0), 0, start, [start])]
    visited = set()

    while open_set:
        f, g, current, path = heapq.heappop(open_set)
        if current == goal:
            return path, g
        if current in visited:
            continue
        visited.add(current)

        for neighbor, weight in graph.get(current, []):
            if neighbor not in visited:
                new_g = g + weight
                new_f = new_g + heuristic.get(neighbor, 0)
                heapq.heappush(open_set, (new_f, new_g, neighbor, path + [neighbor]))

    return [], float("inf")
