"""
Binary Search Tree (BST)

Property: for every node, all values in left subtree < node < all values in right subtree.
This enables O(log n) search, insert, delete (on average, balanced tree).
Worst case (degenerate/skewed tree): O(n) — essentially a linked list.

Traversals:
- Inorder (Left, Root, Right): gives sorted output
- Preorder (Root, Left, Right): useful for serialization
- Postorder (Left, Right, Root): useful for deletion
- Level Order (BFS): breadth-first, level by level
"""

from typing import Optional, Any
from collections import deque


class TreeNode:
    def __init__(self, val: int, left=None, right=None):
        self.val = val
        self.left: Optional["TreeNode"] = left
        self.right: Optional["TreeNode"] = right


class BinarySearchTree:
    """BST with standard operations and traversals."""

    def __init__(self):
        self.root: Optional[TreeNode] = None

    def insert(self, val: int):
        """O(log n) average, O(n) worst case."""
        self.root = self._insert(self.root, val)

    def _insert(self, node: Optional[TreeNode], val: int) -> TreeNode:
        if not node:
            return TreeNode(val)
        if val < node.val:
            node.left = self._insert(node.left, val)
        elif val > node.val:
            node.right = self._insert(node.right, val)
        return node

    def search(self, val: int) -> bool:
        return self._search(self.root, val)

    def _search(self, node: Optional[TreeNode], val: int) -> bool:
        if not node:
            return False
        if val == node.val:
            return True
        return self._search(node.left if val < node.val else node.right, val)

    def delete(self, val: int):
        self.root = self._delete(self.root, val)

    def _delete(self, node: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not node:
            return None
        if val < node.val:
            node.left = self._delete(node.left, val)
        elif val > node.val:
            node.right = self._delete(node.right, val)
        else:
            # Node found — three cases
            if not node.left:
                return node.right
            if not node.right:
                return node.left
            # Two children: replace with inorder successor (smallest in right subtree)
            successor = self._find_min(node.right)
            node.val = successor.val
            node.right = self._delete(node.right, successor.val)
        return node

    def _find_min(self, node: TreeNode) -> TreeNode:
        while node.left:
            node = node.left
        return node

    def find_min(self) -> Optional[int]:
        if not self.root:
            return None
        return self._find_min(self.root).val

    def find_max(self) -> Optional[int]:
        if not self.root:
            return None
        node = self.root
        while node.right:
            node = node.right
        return node.val

    # --- Traversals ---

    def inorder(self) -> list[int]:
        """Left → Root → Right. Gives SORTED output for BST."""
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.val)
            self._inorder(node.right, result)

    def preorder(self) -> list[int]:
        """Root → Left → Right."""
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node:
            result.append(node.val)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self) -> list[int]:
        """Left → Right → Root."""
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.val)

    def level_order(self) -> list[list[int]]:
        """BFS level by level."""
        if not self.root:
            return []
        result, queue = [], deque([self.root])
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)
        return result

    def height(self) -> int:
        return self._height(self.root)

    def _height(self, node) -> int:
        if not node:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))

    def is_valid_bst(self) -> bool:
        return self._is_valid(self.root, float("-inf"), float("inf"))

    def _is_valid(self, node, min_val, max_val) -> bool:
        if not node:
            return True
        if node.val <= min_val or node.val >= max_val:
            return False
        return self._is_valid(node.left, min_val, node.val) and self._is_valid(node.right, node.val, max_val)

    def lowest_common_ancestor(self, p: int, q: int) -> Optional[int]:
        """LCA in BST: use BST property to decide direction. O(log n)."""
        node = self.root
        while node:
            if p < node.val and q < node.val:
                node = node.left
            elif p > node.val and q > node.val:
                node = node.right
            else:
                return node.val
        return None
