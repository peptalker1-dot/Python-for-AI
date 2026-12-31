"""
await pauses the current coroutine until an awaitable operation can provide its result.
"""
import asyncio

async def greet():
    print("Hello")
    await asyncio.sleep(2)
    print("Welcome to Python AI")

asyncio.run(greet())