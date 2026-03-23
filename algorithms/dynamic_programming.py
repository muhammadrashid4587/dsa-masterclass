"""
Dynamic Programming — Solve problems by breaking them into overlapping subproblems.

Key idea: if a problem has OPTIMAL SUBSTRUCTURE and OVERLAPPING SUBPROBLEMS,
we can solve it efficiently by storing and reusing solutions to subproblems.

Two approaches:
1. Top-down (memoization): recursive + cache
2. Bottom-up (tabulation): iterative, fill table from base cases
"""


def fibonacci(n: int) -> int:
    """
    Fibonacci with tabulation. O(n) time, O(1) space.
    Naive recursion: O(2^n). Memoization: O(n) time, O(n) space.
    """
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def longest_common_subsequence(s1: str, s2: str) -> int:
    """
    LCS — Find the longest subsequence common to both strings.

    dp[i][j] = LCS of s1[:i] and s2[:j]
    If s1[i-1] == s2[j-1]: dp[i][j] = dp[i-1][j-1] + 1
    Else: dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    Time: O(m*n), Space: O(m*n)
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]


def knapsack_01(weights: list[int], values: list[int], capacity: int) -> int:
    """
    0/1 Knapsack — Each item can be taken or left (no fractions).

    dp[i][w] = max value using first i items with capacity w
    If w_i > w: dp[i][w] = dp[i-1][w]  (can't take item)
    Else: dp[i][w] = max(dp[i-1][w], dp[i-1][w-w_i] + v_i)

    Time: O(n*W), Space: O(n*W)
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if weights[i - 1] <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - weights[i - 1]] + values[i - 1])

    return dp[n][capacity]


def edit_distance(s1: str, s2: str) -> int:
    """
    Levenshtein Distance — Min operations to transform s1 into s2.
    Operations: insert, delete, replace (each costs 1).

    dp[i][j] = edit distance between s1[:i] and s2[:j]

    Applications: spell checking, DNA sequence alignment, diff tools.
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],      # Delete
                    dp[i][j - 1],      # Insert
                    dp[i - 1][j - 1],  # Replace
                )

    return dp[m][n]


def coin_change(coins: list[int], amount: int) -> int:
    """
    Minimum coins to make amount. Returns -1 if impossible.

    dp[i] = min coins needed for amount i
    dp[i] = min(dp[i - coin] + 1) for each coin

    Time: O(amount * n_coins)
    """
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1

    return dp[amount] if dp[amount] != float("inf") else -1


def longest_increasing_subsequence(nums: list[int]) -> int:
    """
    LIS — Length of longest strictly increasing subsequence.

    O(n log n) solution using patience sorting (binary search).
    Maintain tails array: tails[i] = smallest tail element for
    increasing subsequence of length i+1.
    """
    if not nums:
        return 0

    from bisect import bisect_left
    tails = []
    for num in nums:
        pos = bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num

    return len(tails)
