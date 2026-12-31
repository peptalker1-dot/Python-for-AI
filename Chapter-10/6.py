#Concurrent execution using asyncio.gather()
import asyncio
import time

async def task(name, delay):
    print(f"{name} started")
    await asyncio.sleep(delay)
    print(f"{name} completed")

async def main():
    start = time.perf_counter()

    await asyncio.gather(
        task("Task A", 2),
        task("Task B", 2),
        task("Task C", 2)
    )

    print("Time:", time.perf_counter() - start)

asyncio.run(main())