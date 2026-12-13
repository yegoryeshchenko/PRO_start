import asyncio
import random
import time
from asyncio import gather

url_list = [
    "google.com",
    "github.com",
    "python.org",
    "youtube.com",
    "reddit.com",
    "wikipedia.org",
    "stackoverflow.com",
]


async def download_page(url: str):
    timeout = random.uniform(1, 5)
    start_time = time.perf_counter()
    await asyncio.sleep(timeout)
    print(f"Page {url} downloaded in {timeout:.2f} seconds")
    print(f"Time elaborated: {time.perf_counter() - start_time:.6f} seconds")


async def main(urls: list[str]):
    await gather(*[download_page(url) for url in urls])



if __name__ == "__main__":
    asyncio.run(main(url_list))