import multiprocessing
import random
import threading
import time


def generate_numbers(n: int) -> list[int]:
    return [random.randint(-100, 1000) for _ in range(n)]


def chunk_sum(chunk: list[int]) -> int:
    return sum(item for item in chunk if item > 0 and item % 2 == 0)


def worker(batch: list[int], k: int, result_list: list[int]) -> None:
    result_list[k] = chunk_sum(batch)


def sum_sequential(numbers: list[int]) -> int:
    print("========================")
    print("Sum in 1 thread:")
    start_time = time.perf_counter()
    total = chunk_sum(numbers)
    print(f"Sum in 1 thread: {total}")
    print(f"Sum in 1 thread took: {time.perf_counter() - start_time:.4f} seconds")
    return total


def sum_multithread(numbers: list[int], threads_amount: int) -> int:
    print("========================")
    print(f"Sum in {threads_amount} threads:")
    result_list = [0] * threads_amount

    start_time = time.perf_counter()
    threads = []
    for k in range(threads_amount):
        batch = numbers[k::threads_amount]
        thread = threading.Thread(target=worker, args=(batch, k, result_list))
        thread.start()
        threads.append(thread)
    for thread in threads:
        thread.join()
    total = sum(result_list)
    print(f"Sum in {threads_amount} threads: {total}")
    print(f"Sum in {threads_amount} threads took: {time.perf_counter() - start_time:.4f} seconds")
    return total


def sum_multiprocess(numbers: list[int], processes_amount: int) -> int:
    print("========================")
    print(f"Sum in {processes_amount} processes:")

    start_time = time.perf_counter()
    chunks = [numbers[k::processes_amount] for k in range(processes_amount)]
    with multiprocessing.Pool(processes_amount) as pool:
        partial_sums = pool.map(chunk_sum, chunks)
    total = sum(partial_sums)
    print(f"Sum in {processes_amount} processes: {total}")
    print(f"Sum in {processes_amount} processes took: {time.perf_counter() - start_time:.4f} seconds")
    return total


if __name__ == "__main__":
    my_list = generate_numbers(100_000_000)

    sum_sequential(my_list)
    print("\n========================")
    sum_multithread(my_list, 4)
    print("\n========================")
    sum_multiprocess(my_list, 4)
