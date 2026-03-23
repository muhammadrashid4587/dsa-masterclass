"""
Sorting Algorithms — From O(n²) basics to O(n log n) and O(n) linear sorts.

Choosing the right sort:
- Small arrays (n < 50): Insertion sort (low overhead, good cache)
- General purpose: Merge sort (stable, guaranteed O(n log n))
- In-place needed: Quick sort (avg O(n log n), O(1) extra space)
- Nearly sorted: Insertion sort (O(n) best case)
- Known small range: Counting sort (O(n+k) linear time)
"""


def bubble_sort(arr: list) -> list:
    """
    O(n²) — Repeatedly swap adjacent elements if out of order.
    Simple but slow. Only use for education or tiny arrays.
    Best: O(n) if already sorted (with early termination).
    """
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def selection_sort(arr: list) -> list:
    """
    O(n²) — Find minimum, put it in correct position. Always O(n²).
    Minimizes swaps (n-1 swaps total), but not adaptive.
    """
    arr = arr.copy()
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def insertion_sort(arr: list) -> list:
    """
    O(n²) average, O(n) best — Insert each element into its correct position.
    Excellent for small or nearly sorted arrays. Stable. In-place.
    Used as the base case in Timsort and Introsort.
    """
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(arr: list) -> list:
    """
    O(n log n) — Divide and Conquer. Split in half, sort each, merge.
    Guaranteed O(n log n) in ALL cases. Stable. But uses O(n) extra space.

    The merge step: two sorted arrays → one sorted array in O(n).
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left: list, right: list) -> list:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr: list) -> list:
    """
    O(n log n) average, O(n²) worst — Partition around pivot, recurse.
    In-place (O(log n) stack space). Not stable.
    Fastest in practice due to cache locality and small constants.
    """
    arr = arr.copy()
    _quick_sort(arr, 0, len(arr) - 1)
    return arr


def _quick_sort(arr, low, high):
    if low < high:
        pivot_idx = _partition(arr, low, high)
        _quick_sort(arr, low, pivot_idx - 1)
        _quick_sort(arr, pivot_idx + 1, high)


def _partition(arr, low, high) -> int:
    """Lomuto partition: pivot = last element."""
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def heap_sort(arr: list) -> list:
    """
    O(n log n) — Build max-heap, repeatedly extract maximum.
    In-place, not stable. Guaranteed O(n log n) but slower than
    quicksort in practice (poor cache locality).
    """
    arr = arr.copy()
    n = len(arr)

    # Build max heap (heapify from last parent down to root)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(arr, n, i)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        _sift_down(arr, i, 0)

    return arr


def _sift_down(arr, size, i):
    largest = i
    left, right = 2 * i + 1, 2 * i + 2
    if left < size and arr[left] > arr[largest]:
        largest = left
    if right < size and arr[right] > arr[largest]:
        largest = right
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        _sift_down(arr, size, largest)


def counting_sort(arr: list[int]) -> list[int]:
    """
    O(n + k) — Count occurrences, compute positions. k = range of values.
    LINEAR time! But only works for non-negative integers with known range.
    Stable. Uses O(k) extra space.
    """
    if not arr:
        return []
    max_val = max(arr)
    count = [0] * (max_val + 1)
    for x in arr:
        count[x] += 1
    result = []
    for val, cnt in enumerate(count):
        result.extend([val] * cnt)
    return result


def radix_sort(arr: list[int]) -> list[int]:
    """
    O(d * (n + k)) — Sort digit by digit using counting sort.
    d = number of digits, k = base (10). Linear for fixed-length integers.
    """
    if not arr:
        return []
    arr = arr.copy()
    max_val = max(arr)
    exp = 1
    while max_val // exp > 0:
        arr = _counting_sort_by_digit(arr, exp)
        exp *= 10
    return arr


def _counting_sort_by_digit(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * 10
    for x in arr:
        idx = (x // exp) % 10
        count[idx] += 1
    for i in range(1, 10):
        count[i] += count[i - 1]
    for x in reversed(arr):
        idx = (x // exp) % 10
        output[count[idx] - 1] = x
        count[idx] -= 1
    return output
