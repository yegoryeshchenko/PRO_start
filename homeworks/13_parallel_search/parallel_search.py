import multiprocessing
import threading
import time
from pathlib import Path


def search_text(path_to_file, text_to_search: str) -> int:
    counter = 0
    with open(path_to_file, "r", encoding="utf-8") as f:
        for line in f:
            if text_to_search in line:
                counter += 1
    return counter


def get_all_paths() -> list[Path]:
    return sorted(Path(__file__).parent.glob("text_files/*.txt"))


def sequential_search(text_to_search: str) -> int:
    total_matches = 0
    start_time = time.perf_counter()
    for path in get_all_paths():
        matches = search_text(path, text_to_search)
        total_matches += matches
    print("\n===================================")
    print(f"Sequential search")
    print(f"Elapsed time: {(time.perf_counter() - start_time):.6f} seconds")
    print(f"Total number of matches: {total_matches}")
    return total_matches


def worker(paths, text_to_search, results):
    for path in paths:
        results[path.name] = search_text(path, text_to_search)


def search_text_multithreading(text_to_search: str, workers: int = 4) -> int:
    paths = get_all_paths()
    workers = min(workers, len(paths))
    results = {}
    threads = []
    start_time = time.perf_counter()
    for k in range(workers):
        thread = threading.Thread(target=worker, args=(paths[k::workers], text_to_search, results))
        thread.start()
        threads.append(thread)
    for thread in threads:
        thread.join()
    total_matches = sum(results.values())
    print("\n===================================")
    print(f"Multithreaded search ({workers} threads)")
    print(f"Elapsed time: {(time.perf_counter() - start_time):.6f} seconds")
    print(f"Total number of matches: {total_matches}")
    return total_matches


def search_text_multiprocessing(text_to_search: str, workers: int = 4) -> int:
    paths = get_all_paths()
    workers = min(workers, len(paths))
    start_time = time.perf_counter()
    with multiprocessing.Pool(workers) as pool:
        results = pool.starmap(search_text, [(path, text_to_search) for path in paths])
    total_matches = sum(results)
    print("\n===================================")
    print(f"Multiprocessing search ({workers} processes)")
    print(f"Elapsed time: {(time.perf_counter() - start_time):.6f} seconds")
    print(f"Total number of matches: {total_matches}")
    return total_matches


if __name__ == "__main__":
    sequential_search("hillel")
    search_text_multithreading("hillel", workers=3)
    search_text_multiprocessing("hillel", workers=3)
