"""Tests for algorithms."""

import pytest
import random
from algorithms.sorting import bubble_sort, merge_sort, quick_sort, heap_sort, counting_sort, radix_sort
from algorithms.searching import binary_search, binary_search_leftmost
from algorithms.dynamic_programming import fibonacci, longest_common_subsequence, knapsack_01, edit_distance, coin_change, longest_increasing_subsequence
from algorithms.backtracking import n_queens, permutations, subsets
from algorithms.string_algorithms import kmp_search, rabin_karp, z_algorithm, longest_palindrome


class TestSorting:
    def test_all_sorts_random(self):
        arr = random.sample(range(100), 20)
        expected = sorted(arr)
        assert bubble_sort(arr) == expected
        assert merge_sort(arr) == expected
        assert quick_sort(arr) == expected
        assert heap_sort(arr) == expected

    def test_empty(self):
        assert merge_sort([]) == []

    def test_single(self):
        assert quick_sort([1]) == [1]

    def test_counting_sort(self):
        assert counting_sort([4, 2, 2, 8, 3, 3, 1]) == [1, 2, 2, 3, 3, 4, 8]

    def test_radix_sort(self):
        assert radix_sort([170, 45, 75, 90, 802, 24, 2, 66]) == [2, 24, 45, 66, 75, 90, 170, 802]


class TestSearching:
    def test_binary_search(self):
        arr = [1, 3, 5, 7, 9, 11]
        assert binary_search(arr, 7) == 3
        assert binary_search(arr, 4) == -1

    def test_leftmost(self):
        assert binary_search_leftmost([1, 2, 2, 2, 3], 2) == 1


class TestDP:
    def test_fibonacci(self):
        assert fibonacci(10) == 55

    def test_lcs(self):
        assert longest_common_subsequence("ABCBDAB", "BDCAB") == 4

    def test_knapsack(self):
        assert knapsack_01([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9

    def test_edit_distance(self):
        assert edit_distance("kitten", "sitting") == 3

    def test_coin_change(self):
        assert coin_change([1, 5, 10, 25], 30) == 2  # 25 + 5

    def test_lis(self):
        assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4


class TestBacktracking:
    def test_n_queens(self):
        assert len(n_queens(4)) == 2
        assert len(n_queens(8)) == 92

    def test_permutations(self):
        assert len(permutations([1, 2, 3])) == 6

    def test_subsets(self):
        assert len(subsets([1, 2, 3])) == 8


class TestStrings:
    def test_kmp(self):
        assert kmp_search("AABAACAADAABAABA", "AABA") == [0, 9, 12]

    def test_rabin_karp(self):
        assert rabin_karp("hello world hello", "hello") == [0, 12]

    def test_palindrome(self):
        assert longest_palindrome("babad") in ("bab", "aba")
        assert longest_palindrome("cbbd") == "bb"
