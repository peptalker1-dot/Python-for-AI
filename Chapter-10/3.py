#These four topics are important for building production-level Python applications, 
# especially AI agents, LLM applications, RAG systems, FastAPI backends and asynchronous APIs.
"""First, understand three programming approaches.
Approach	Meaning
Synchronous	Execute one task, wait for completion, then execute the next.
Asynchronous	While one task waits, another task can make progress.
Parallel	Multiple tasks execute at the same time, typically on multiple CPU cores.

An LLM API might take several seconds to respond.
With synchronous programming, your application thread waits during the API request.
With asynchronous programming, the event loop can run other tasks while the API request is waiting.
The async keyword defines a coroutine function.
"""
async def greet():
    print("Hello, Manjesh!")