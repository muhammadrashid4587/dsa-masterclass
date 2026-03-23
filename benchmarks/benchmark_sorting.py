"""Benchmark sorting algorithms — visualize O(n²) vs O(n log n)."""

import time
import random
import matplotlib.pyplot as plt
from algorithms.sorting import bubble_sort, insertion_sort, merge_sort, quick_sort, heap_sort


def benchmark(sort_fn, sizes):
    times = []
    for n in sizes:
        arr = random.sample(range(n * 10), n)
        start = time.time()
        sort_fn(arr)
        times.append(time.time() - start)
    return times


def main():
    sizes = [100, 500, 1000, 2000, 5000]
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort,
        "Heap Sort": heap_sort,
    }

    plt.figure(figsize=(10, 6))
    for name, fn in algorithms.items():
        try:
            times = benchmark(fn, sizes)
            plt.plot(sizes, times, "o-", label=name)
        except Exception as e:
            print(f"{name} failed: {e}")

    plt.xlabel("Input Size (n)")
    plt.ylabel("Time (seconds)")
    plt.title("Sorting Algorithm Benchmark")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig("sorting_benchmark.png", dpi=150)
    print("Saved to sorting_benchmark.png")


if __name__ == "__main__":
    main()
