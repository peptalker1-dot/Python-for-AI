"""
Creating tasks with asyncio.create_task()
create_task() schedules a coroutine to run concurrently.
The two tasks can make progress concurrently.

Difference:
gather()	create_task()
Runs multiple awaitables together	Schedules an individual coroutine
Returns results collectively	Returns a Task object
Convenient for grouped work	Useful for managing task lifecycles
"""
import asyncio

async def fetch_data():
    await asyncio.sleep(1)
    raise ValueError("API request failed")

async def main():
    try:
        await fetch_data()

    except ValueError as error:
        print("Error:", error)

asyncio.run(main())