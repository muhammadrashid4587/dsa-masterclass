"""Tests for data structures."""

import pytest
from data_structures.linked_list import SinglyLinkedList
from data_structures.stack_queue import Stack, Queue, MonotonicStack
from data_structures.binary_tree import BinarySearchTree
from data_structures.graph import Graph
from data_structures.disjoint_set import UnionFind


def test_linked_list():
    ll = SinglyLinkedList()
    ll.insert_head(3)
    ll.insert_head(2)
    ll.insert_head(1)
    assert ll.to_list() == [1, 2, 3]
    ll.reverse()
    assert ll.to_list() == [3, 2, 1]
    assert ll.find_middle() == 2
    assert ll.search(2)
    assert not ll.search(5)


def test_stack():
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    assert s.pop() == 3
    assert s.peek() == 2
    assert len(s) == 2


def test_queue():
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert q.dequeue() == 1
    assert q.peek() == 2


def test_monotonic_stack():
    assert MonotonicStack.next_greater_element([4, 5, 2, 25]) == [5, 25, 25, -1]


def test_bst():
    bst = BinarySearchTree()
    for v in [5, 3, 7, 1, 4, 6, 8]:
        bst.insert(v)
    assert bst.inorder() == [1, 3, 4, 5, 6, 7, 8]
    assert bst.search(4)
    assert not bst.search(10)
    assert bst.is_valid_bst()
    assert bst.find_min() == 1
    assert bst.find_max() == 8
    assert bst.lowest_common_ancestor(1, 4) == 3


def test_graph_bfs_dfs():
    g = Graph()
    for u, v in [(1, 2), (1, 3), (2, 4), (3, 4)]:
        g.add_edge(u, v)
    assert set(g.bfs(1)) == {1, 2, 3, 4}
    assert set(g.dfs(1)) == {1, 2, 3, 4}


def test_topological_sort():
    g = Graph(directed=True)
    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("C", "D")
    order = g.topological_sort()
    assert order.index("A") < order.index("B")
    assert order.index("A") < order.index("C")


def test_union_find():
    uf = UnionFind(5)
    uf.union(0, 1)
    uf.union(2, 3)
    assert uf.is_connected(0, 1)
    assert not uf.is_connected(0, 2)
    uf.union(1, 3)
    assert uf.is_connected(0, 3)
    assert uf.num_components() == 2
