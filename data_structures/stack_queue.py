"""
Stack, Queue, Deque, and Priority Queue.

Stack (LIFO): Last In, First Out — like a stack of plates
Queue (FIFO): First In, First Out — like a line at a store
Deque: Double-ended queue — insert/remove from both ends
Priority Queue: Elements come out in priority order (uses heap)
"""

from typing import Any, Optional
import heapq


class Stack:
    """
    Stack — LIFO data structure.
    All operations O(1).

    Uses: function call stack, undo operations, expression parsing,
          DFS traversal, balanced parentheses checking.
    """

    def __init__(self):
        self._data: list = []

    def push(self, val: Any):
        self._data.append(val)

    def pop(self) -> Any:
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._data.pop()

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._data[-1]

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def __len__(self) -> int:
        return len(self._data)


class Queue:
    """
    Queue — FIFO data structure using circular array.

    Uses: BFS traversal, task scheduling, buffering,
          printer queue, message queues.
    """

    def __init__(self, capacity: int = 1000):
        self._data = [None] * capacity
        self._head = 0
        self._tail = 0
        self._size = 0
        self._capacity = capacity

    def enqueue(self, val: Any):
        if self._size == self._capacity:
            raise OverflowError("Queue is full")
        self._data[self._tail] = val
        self._tail = (self._tail + 1) % self._capacity
        self._size += 1

    def dequeue(self) -> Any:
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        val = self._data[self._head]
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        return val

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("Peek at empty queue")
        return self._data[self._head]

    def is_empty(self) -> bool:
        return self._size == 0

    def __len__(self) -> int:
        return self._size


class Deque:
    """Double-ended queue — O(1) operations on both ends."""

    def __init__(self):
        self._data: list = []

    def add_front(self, val):
        self._data.insert(0, val)

    def add_rear(self, val):
        self._data.append(val)

    def remove_front(self) -> Any:
        if not self._data:
            raise IndexError("Empty deque")
        return self._data.pop(0)

    def remove_rear(self) -> Any:
        if not self._data:
            raise IndexError("Empty deque")
        return self._data.pop()

    def __len__(self) -> int:
        return len(self._data)


class MonotonicStack:
    """
    Monotonic Stack — maintains elements in sorted order.

    Classic use: finding "next greater element" for each element.
    The stack always holds elements in decreasing order.
    When we see a larger element, we pop smaller ones (they found their answer).

    Time: O(n) — each element pushed and popped at most once.
    """

    @staticmethod
    def next_greater_element(nums: list[int]) -> list[int]:
        """For each element, find the next element that is greater. -1 if none."""
        result = [-1] * len(nums)
        stack = []  # Stores indices

        for i in range(len(nums)):
            while stack and nums[i] > nums[stack[-1]]:
                idx = stack.pop()
                result[idx] = nums[i]
            stack.append(i)

        return result


class PriorityQueue:
    """Priority Queue using min-heap. O(log n) push/pop."""

    def __init__(self):
        self._heap: list = []

    def push(self, priority: float, item: Any):
        heapq.heappush(self._heap, (priority, item))

    def pop(self) -> tuple[float, Any]:
        if not self._heap:
            raise IndexError("Empty priority queue")
        return heapq.heappop(self._heap)

    def peek(self) -> tuple[float, Any]:
        if not self._heap:
            raise IndexError("Empty priority queue")
        return self._heap[0]

    def is_empty(self) -> bool:
        return len(self._heap) == 0

    def __len__(self) -> int:
        return len(self._heap)
