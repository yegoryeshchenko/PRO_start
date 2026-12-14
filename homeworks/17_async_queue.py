import asyncio
import random
from asyncio import gather

CONSUMERS_COUNT = 3


async def producer(queue: asyncio.Queue, consumers_count: int):
    for i in range(10):
        await queue.put(f"Task {i}")
        print(f"Task {i} added to queue")
        await asyncio.sleep(1)
    for _ in range(consumers_count):
        await queue.put(None)


async def consumer(queue: asyncio.Queue, name: int):
    while True:
        task = await queue.get()
        if task is None:
            queue.task_done()
            print(f"Consumer {name} received stop signal and exited")
            break
        print(f"Consumer {name} has started processing the task {task}")
        await asyncio.sleep(random.uniform(2, 3))
        queue.task_done()
        print(f"Consumer {name} has processed the task {task}")


async def main():
    queue = asyncio.Queue(maxsize=5)
    consumers = [consumer(queue, name) for name in range(1, CONSUMERS_COUNT + 1)]
    await gather(producer(queue, CONSUMERS_COUNT), *consumers)


if __name__ == "__main__":
    asyncio.run(main())
