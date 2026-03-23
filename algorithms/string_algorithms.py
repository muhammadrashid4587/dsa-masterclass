"""
String Algorithms — Pattern matching and string processing.
"""


def kmp_search(text: str, pattern: str) -> list[int]:
    """
    KMP (Knuth-Morris-Pratt) — O(n+m) pattern matching.

    Key idea: when a mismatch occurs, we DON'T restart from scratch.
    The failure function tells us where to continue matching,
    based on the longest proper prefix that is also a suffix.

    Example: pattern "ABABC", failure = [0,0,1,2,0]
    If mismatch at index 4 ('C'), we know "AB" matches, jump to index 2.
    """
    if not pattern:
        return []

    # Build failure function (partial match table)
    failure = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = failure[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        failure[i] = j

    # Search
    matches = []
    j = 0
    for i in range(len(text)):
        while j > 0 and text[i] != pattern[j]:
            j = failure[j - 1]
        if text[i] == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - len(pattern) + 1)
            j = failure[j - 1]

    return matches


def rabin_karp(text: str, pattern: str, base: int = 256, mod: int = 101) -> list[int]:
    """
    Rabin-Karp — O(n+m) average using rolling hash.

    Instead of comparing characters, compare HASHES.
    Rolling hash: when sliding the window, update hash in O(1)
    by removing the leftmost character and adding the rightmost.

    Hash collision possible → verify matches with actual comparison.
    """
    n, m = len(text), len(pattern)
    if m > n:
        return []

    matches = []
    p_hash = 0
    t_hash = 0
    h = pow(base, m - 1, mod)

    # Compute initial hashes
    for i in range(m):
        p_hash = (base * p_hash + ord(pattern[i])) % mod
        t_hash = (base * t_hash + ord(text[i])) % mod

    for i in range(n - m + 1):
        if p_hash == t_hash and text[i : i + m] == pattern:
            matches.append(i)

        if i < n - m:
            t_hash = (base * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % mod
            if t_hash < 0:
                t_hash += mod

    return matches


def z_algorithm(s: str) -> list[int]:
    """
    Z-Algorithm — O(n). Compute Z-array where Z[i] = length of longest
    substring starting at i that matches a prefix of s.

    Used for pattern matching: concatenate pattern + "$" + text,
    then Z values equal to len(pattern) indicate match positions.
    """
    n = len(s)
    z = [0] * n
    z[0] = n
    l, r = 0, 0

    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]

    return z


def longest_palindrome(s: str) -> str:
    """
    Longest Palindromic Substring — O(n) using Manacher's algorithm.

    Transform "abc" → "^#a#b#c#$" to handle even/odd length uniformly.
    Maintain a center and right boundary of the rightmost palindrome.
    """
    if not s:
        return ""

    t = "^#" + "#".join(s) + "#$"
    n = len(t)
    p = [0] * n
    center = right = 0

    for i in range(1, n - 1):
        mirror = 2 * center - i
        if i < right:
            p[i] = min(right - i, p[mirror])
        while t[i + 1 + p[i]] == t[i - 1 - p[i]]:
            p[i] += 1
        if i + p[i] > right:
            center, right = i, i + p[i]

    max_len = max(p)
    center_idx = p.index(max_len)
    start = (center_idx - max_len) // 2
    return s[start : start + max_len]
