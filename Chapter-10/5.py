"""
The event loop is the central scheduler of asyncio.
It manages coroutines and resumes them when their awaited operations are ready.
Think of an event loop as a restaurant manager:
- Customer A places an order.
- Customer A's food is being prepared.
- Instead of waiting, the manager handles Customer B.
- When Customer A's food is ready, the manager continues serving Customer A.
Sequential async vs concurrent async
This is one of the most important concepts for interviews.
"""
import asyncio
import time

async def task(name, delay):
    print(f"{name} started")
    await asyncio.sleep(delay)
    print(f"{name} completed")

async def main():
    start = time.perf_counter()

    await task("Task A", 2)
    await task("Task B", 2)
    await task("Task C", 2)

    print("Time:", time.perf_counter() - start)

asyncio.run(main())