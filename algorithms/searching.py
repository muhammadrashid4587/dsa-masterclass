"""
Searching Algorithms

Binary search is one of the most important algorithms in CS:
- O(log n): halve the search space each step
- Requires sorted input
- Used everywhere: databases, file systems, library functions
"""


def binary_search(arr: list, target) -> int:
    """
    O(log n) — Classic binary search. Returns index or -1.
    The key insight: if arr[mid] < target, answer must be in right half.
    """
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2  # Avoid overflow
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_leftmost(arr: list, target) -> int:
    """Find leftmost (first) occurrence of target. O(log n)."""
    left, right = 0, len(arr)
    while left < right:
        mid = left + (right - left) // 2
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left if left < len(arr) and arr[left] == target else -1


def binary_search_rightmost(arr: list, target) -> int:
    """Find rightmost (last) occurrence of target. O(log n)."""
    left, right = 0, len(arr)
    while left < right:
        mid = left + (right - left) // 2
        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid
    return left - 1 if left > 0 and arr[left - 1] == target else -1


def interpolation_search(arr: list, target) -> int:
    """
    O(log log n) average for uniformly distributed data.
    Instead of always going to mid, estimate position based on value.
    Like looking up a name in a phone book — you don't start in the middle
    for names starting with 'Z'.
    """
    low, high = 0, len(arr) - 1
    while low <= high and arr[low] <= target <= arr[high]:
        if arr[high] == arr[low]:
            return low if arr[low] == target else -1
        pos = low + int((target - arr[low]) * (high - low) / (arr[high] - arr[low]))
        pos = max(low, min(high, pos))
        if arr[pos] == target:
            return pos
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    return -1


def exponential_search(arr: list, target) -> int:
    """
    O(log n) — Find range using exponential jumps, then binary search.
    Useful when the target is near the beginning of a large array.
    """
    if not arr:
        return -1
    if arr[0] == target:
        return 0

    bound = 1
    while bound < len(arr) and arr[bound] <= target:
        bound *= 2

    left = bound // 2
    right = min(bound, len(arr) - 1)

    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
