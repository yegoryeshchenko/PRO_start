import multiprocessing
import os
import re
import threading
import time

import requests
from urllib.parse import urlparse, unquote

url_list = ["https://httpbin.org/delay/2",
            "https://httpbin.org/delay/2",
            "https://httpbin.org/delay/2",
            "https://httpbin.org/image/png",
            "https://httpbin.org/image/jpeg",
            "https://httpbin.org/html",
            "https://picsum.photos/1000/1000",
            "https://raw.githubusercontent.com/python/cpython/main/README.rst"]

DOWNLOAD_DIR = "downloaded_files"

os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def get_filename(response: requests.Response, index: int) -> str:
    name = ""
    content_disposition = response.headers.get("Content-Disposition")
    if content_disposition:
        match = re.search(r'filename="?([^";]+)"?', content_disposition)
        if match:
            name = match.group(1)
    if not name:
        name = os.path.basename(unquote(urlparse(response.url).path))
    name = os.path.basename(name.strip())
    if not name:
        name = "file"
    return f"{index}_{name}"


def download_file(url: str, index: int) -> None:
    response = requests.get(url, stream=True, timeout=15)
    response.raise_for_status()
    filename = get_filename(response, index)
    with open(os.path.join(DOWNLOAD_DIR, filename), "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    print(f"Download of the file {filename} completed")


def download_in_one_thread() -> None:
    print("========================")
    print("Downloading in 1 thread:")
    start_time = time.time()
    for i, url in enumerate(url_list):
        download_file(url, i)
    print(f"Downloading in 1 thread took: {time.time() - start_time}")


def worker(batch: list[tuple[int, str]]) -> None:
    for index, url in batch:
        download_file(url, index)


def download_multithread(threads_amount: int) -> None:
    print("========================")
    print(f"Downloading in {threads_amount} threads:")
    pairs = list(enumerate(url_list))
    threads_amount = min(threads_amount, len(pairs))

    start_time = time.time()
    threads = []
    for k in range(threads_amount):
        batch = pairs[k::threads_amount]
        thread = threading.Thread(target=worker, args=(batch,))
        thread.start()
        threads.append(thread)
    for thread in threads:
        thread.join()
    print(f"Downloading in {threads_amount} threads took: {time.time() - start_time}")

def download_multiprocess(processes_amount: int) -> None:
    print("========================")
    print(f"Downloading in {processes_amount} processes:")
    pairs = list(enumerate(url_list))
    processes_amount = min(processes_amount, len(pairs))

    start_time = time.time()
    processes = []
    for k in range(processes_amount):
        batch = pairs[k::processes_amount]
        process = multiprocessing.Process(target=worker, args=(batch,))
        process.start()
        processes.append(process)
    for process in processes:
        process.join()
    print(f"Downloading in {processes_amount} processes took: {time.time() - start_time}")


if __name__ == "__main__":
    download_in_one_thread()
    print("\n========================")
    download_multithread(3)
    download_multithread(5)
    download_multithread(8)
    print("\n========================")
    download_multiprocess(3)
    download_multiprocess(5)
    download_multiprocess(8)
