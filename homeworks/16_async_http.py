import asyncio
from asyncio import gather

import aiohttp

url_list = ["https://httpbin.org/delay/3",
            "https://httpbin.org/delay/2",
            "https://httpbin.org/delay/4",
            "https://httpbin.org/wrong/",
            "https://httpbin.org/delay/1",
            "https://hard.rozetka.com.ua/ua/videocards/c80087/"]


async def fetch_content(url: str):
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url) as response:
                await response.text()
            return response.status
        except asyncio.TimeoutError:
            return f"Connection to {url} failed due to a timeout error."
        except aiohttp.ClientError:
            return f"Connection error: {url}"


async def fetch_all(urls: list[str]):
    results = await gather(*[fetch_content(url) for url in urls])
    for url, status in zip(urls, results):
        print(f"URL: {url}, Status: {status}")


if __name__ == "__main__":
    asyncio.run(fetch_all(url_list))
