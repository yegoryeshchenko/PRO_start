import math
import multiprocessing
import sys
import time

sys.set_int_max_str_digits(0)  # allow printing/str() of huge ints


def factorial_sequential(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def partial_factorial(start, end):
    if start < 1:
        raise ValueError("start must be >= 1")
    result = 1
    for i in range(start, end + 1):
        result *= i
    return result


def split_range(n, k):
    size, rem = divmod(n, k)
    start = 1
    split_list = []
    for i in range(k):
        batch = size + 1 if i < rem else size
        end = start + batch - 1
        split_list.append((start, end))
        start = end + 1
    return split_list


def run_sequential(n: int) -> int:
    start_time = time.perf_counter()
    result = factorial_sequential(n)
    elapsed = time.perf_counter() - start_time
    digits = str(result)
    print("\n===================================")
    print("Sequential factorial")
    print(f"Elapsed time: {elapsed:.6f} seconds")
    print(f"Digits: {len(digits)}")
    print(f"Starts with: {digits[:10]}, ends with: {digits[-10:]}")
    return result


def run_multiprocessing(n: int, workers: int = 4) -> int:
    workers = max(1, min(workers, n))
    batches = split_range(n, workers)
    start_time = time.perf_counter()
    with multiprocessing.Pool(workers) as pool:
        partials = pool.starmap(partial_factorial, batches)
    result = math.prod(partials)
    elapsed = time.perf_counter() - start_time
    digits = str(result)
    print("\n===================================")
    print(f"Multiprocessing factorial ({workers} processes)")
    print(f"Elapsed time: {elapsed:.6f} seconds")
    print(f"Digits: {len(digits)}")
    print(f"Starts with: {digits[:10]}, ends with: {digits[-10:]}")
    return result


if __name__ == "__main__":
    n = 100_000
    seq = run_sequential(n)
    par = run_multiprocessing(n, 4)
    print(f"\nResults equal: {seq == par}")
