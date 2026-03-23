"""
Linked Lists — Singly and Doubly linked.

Unlike arrays (contiguous memory), linked lists store elements in nodes
scattered across memory, connected by pointers.

Tradeoffs vs arrays:
+ O(1) insert/delete at known position (no shifting)
+ Dynamic size (no pre-allocation)
- O(n) access (must traverse from head)
- Extra memory for pointers
- Poor cache locality (nodes scattered in memory)
"""

from typing import Optional, Any


class ListNode:
    def __init__(self, val: Any, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


class SinglyLinkedList:
    """Singly linked list with common operations."""

    def __init__(self):
        self.head: Optional[ListNode] = None
        self.size = 0

    def insert_head(self, val: Any):
        """O(1) — just update head pointer."""
        self.head = ListNode(val, self.head)
        self.size += 1

    def insert_tail(self, val: Any):
        """O(n) — must traverse to end."""
        if not self.head:
            self.head = ListNode(val)
        else:
            curr = self.head
            while curr.next:
                curr = curr.next
            curr.next = ListNode(val)
        self.size += 1

    def delete(self, val: Any) -> bool:
        """O(n) — find and remove first occurrence."""
        if not self.head:
            return False
        if self.head.val == val:
            self.head = self.head.next
            self.size -= 1
            return True
        curr = self.head
        while curr.next:
            if curr.next.val == val:
                curr.next = curr.next.next
                self.size -= 1
                return True
            curr = curr.next
        return False

    def search(self, val: Any) -> bool:
        """O(n) — linear search through nodes."""
        curr = self.head
        while curr:
            if curr.val == val:
                return True
            curr = curr.next
        return False

    def reverse(self):
        """
        O(n) — Reverse the list in-place.

        The classic three-pointer technique:
        prev → curr → next_node
        At each step: point curr.next backward to prev, advance all three.
        """
        prev, curr = None, self.head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        self.head = prev

    def detect_cycle(self) -> bool:
        """
        Floyd's Cycle Detection (Tortoise and Hare).

        Two pointers: slow moves 1 step, fast moves 2 steps.
        If there's a cycle, they MUST meet (fast catches slow).
        If no cycle, fast reaches the end.

        Time: O(n), Space: O(1)
        """
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False

    def find_middle(self) -> Optional[Any]:
        """Find middle element using slow/fast pointers. O(n) time, O(1) space."""
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow.val if slow else None

    def to_list(self) -> list:
        result = []
        curr = self.head
        while curr:
            result.append(curr.val)
            curr = curr.next
        return result

    def __len__(self) -> int:
        return self.size

    def __repr__(self) -> str:
        return " -> ".join(str(v) for v in self.to_list()) + " -> None"


class DoublyLinkedList:
    """Doubly linked list — each node has prev and next pointers."""

    class DNode:
        def __init__(self, val, prev=None, next=None):
            self.val = val
            self.prev = prev
            self.next = next

    def __init__(self):
        self.head: Optional[self.DNode] = None
        self.tail: Optional[self.DNode] = None
        self.size = 0

    def insert_head(self, val):
        node = self.DNode(val, next=self.head)
        if self.head:
            self.head.prev = node
        self.head = node
        if not self.tail:
            self.tail = node
        self.size += 1

    def insert_tail(self, val):
        node = self.DNode(val, prev=self.tail)
        if self.tail:
            self.tail.next = node
        self.tail = node
        if not self.head:
            self.head = node
        self.size += 1

    def delete(self, val) -> bool:
        curr = self.head
        while curr:
            if curr.val == val:
                if curr.prev:
                    curr.prev.next = curr.next
                else:
                    self.head = curr.next
                if curr.next:
                    curr.next.prev = curr.prev
                else:
                    self.tail = curr.prev
                self.size -= 1
                return True
            curr = curr.next
        return False

    def traverse_forward(self) -> list:
        result, curr = [], self.head
        while curr:
            result.append(curr.val)
            curr = curr.next
        return result

    def traverse_backward(self) -> list:
        result, curr = [], self.tail
        while curr:
            result.append(curr.val)
            curr = curr.prev
        return result
