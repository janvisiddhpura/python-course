### *Process vs. Thread:*
- An independent program running on the computer with its own dedicated memory space, resources, and variables. **Processes** cannot easily read or write to each other's memory.
- The smallest unit of execution inside a process. A single process can contain many **threads**. All threads within a process **share the same memory** (heap, global variables, and open files), making communication fast but requiring careful coordination.

### *Synchronous vs Asynchronous execution:*
- **Synchronous** execution runs tasks sequentially one after another, whereas **Asynchronous** execution runs multiple tasks concurrently by pausing waiting operations to work on other tasks.
- Following are the topic-wise comparison of **Synchronous** vs **Asynchronous**:
- **Execution Flow:**
    - Sequential and blocking; Task B waits for Task A to finish
    - Concurrent and non-blocking; tasks yield control while waiting
- **Best Workload:**
    - CPU-bound tasks (heavy math, image processing, data analysis)
    - I/O-bound tasks (API calls, database queries, file reading, web scraping)
- **Mechanism:**
    - Standard functions, OS thread, or multiprocessing
    - Single-threaded event loop (`asyncio`), `async`/`await` syntax
- **Complexity:**
    - Simple to write, read, and debug
    - Harder to debug; require async-compatible libraries
- **Popular Libraries:**
    - `requests`, `Flask`, `Django` (traditional views) 
    - `asyncio`, `aiohttp`, `httpx`, `FastAPI`

### *Code Comparison*:
- **Synchronous (Sequential) Example:** Each `time.sleep(2)` blocks the entire program.Total runtime is **4 seconds**.
```python
import time

def fetch_data(task_id):
    print(f"Start {task_id}")
    # blocks the thread
    time.sleep(2)
    print(f"End {task_id}")

fetch_data(1)
fetch_data(2)
```
- **Asynchronous (Concurrent) Example:** `await asyncio.sleep(2)` pauses the function and lets the event loop start the next task immediately. Total runtime is **2 seconds**.
```python
import asyncio

async def fetch_data(task_id):
    print(f"Start {task_id}")
    # yields control back to the event loop
    await asyncio.sleep(2)
    print(f"End {task_id}")

async def main()
    await asyncio.gather(fetch_data(1), fetch_data(2))

asyncio.run(main())
```

#### *When to Use which?*
- **Use Synchronous** when the code does heavy local computation, runs simple scripts, or relies on libraries that do not support.
- **Use Asynchronous** when the application spends most of its time waiting on external networks, APIs, or databases under high concurrency. (Note: Using a blocking call like `requests.get()` inside an `async def` function will freeze the entire event loop.)

### *Threading:*
- The `threading` module helps to run multiple tasks concurrently within a single process.
- It is best suited for I/O-bound-work such as network requests, file reads, or database queries; where the program spends most of its time waiting on external resources.
- There is also `daemon` thread, which'll run until anything even a single script is running in the program.
- Every thread moves through a standard sequence of states:
    - **New:** The thread object is created in code, not yet stated.
    - **Runnable/Ready:** `.start()` is called; the thread is waiting for the operating system's scheduler to assign it CPU time.
    - **Running:** The thread is actively executing instructions.
    - **Blocked/Waiting:** The thread pauses temporarily (e.g., waiting for `time.sleep()`, file I/O, network data, or a `Lock`).
    - **Terminated:** The target function finishes or raises an unhandled exception.
#### **Key Concepts & Tools:**
- **ThreadPoolExecutor:** For managing many threads cleanly, uses `concurrent.futures.ThreadPoolExecutor` to handle worker pools and automatic cleanup without manually tracking `.start()` and `.join()` calls.
- **Daemon Threads:** Passing `daemon=True` creates a background thread that automatically terminates as soon as the main program exits, rather than keeping the script alive.
- **Thread Synchronization (Locks):** As threads share the same memory space, tho threads modifying the same variable at once can cause race conditions. Use `threading.Lock()` (with a `with lock:` block) to ensure only one thread accesses shared data at a time.

**The GIL & When Not to Use Threading:** In standard CPython, the Global Interpreter Loc (GIL) allows only one thread to execute bytecode at any exact instant.

![workload-types](workload.png)

### *Multithreading:*
- It is a technique where a single process creates and executes multiple threads concurrently, allowing tasks to run independently while sharing the same memory space.
- It is used to work multiple work concurrently. e.g., there are 10 servers available with a need to download different things from each server simultaneously.

### *ThreadPoolExecutor:*
- It is a built-in python manager that creates a fixed group/pool of reusable worker threads to run multiple tasks concurrently without managing each thread manually.
#### **The problem it solves:**
- Creating and Destroying thousands of raw `threading.Thread` objects manually wastes memory and can crash the program. `ThreadPoolExecutor` (from Python's `concurrent.futures` module) resolves it by:
    - **Capping concurrency:** Set a limit (e.g., `max_worker=5`) so only 5 threads run at once, while extra tasks wait safely in an internal queue.
    - **Reusing threads:** Once a worker finishes a task, it stays alive and immediately picks up the next task instead of being destroyed.
    - **Returning results easily:** `threading.Thread` can't return values from functions; `ThreadPoolExecutor` collects return values and catches errors automatically.

### *Multi Processing:*
-  It is a built-in module to run multiple independent python processes at the exact same time across different CPU cores. Unlike `threading`, each process gets it own Python interpreter and separate memory space, completely bypassing the Global Interpreter Lock (GIL) for true parallel execution.
- The execution code must wrap inside `if __name__ == "__main__":` to prevent the script from endlessly spawning new processes.

### *ProcessPoolExecutor:*
- It is a high-level Python manager (in the `concurrent.futures` module) that creates a pool of separate worker processes to run CPU-heavy tasks in true parallel across multiple CPU cores.
- While `ThreadPoolExecutor` manages threads inside one process, `ProcessPoolExecutor` manages independent processes - each with its own Python interpreter and memory space - allowing to bypass the Global Interpreter Lock(GIL) and use 100% of the CPU's power.

#### **How It Works?**
    
~ **Spawning Workers:** When the code has `with ProcessPoolExecutor(max_workers=4) as executor:`, Python starts 4 separate background processes.

~ **Pickling Data:** Processes do not share memory, Python serializes (**pickles**) the target function and its arguments, sends them across an inter-process pipe to a free worker, runs the calculation, and pickles the return value back to the main script.

~ **Automatic Cleanup:** When the `with` block finishes, Python automatically shuts down all worker processes and frees their RAM.

- Always wrap the execution block inside `if __name__ == "__main__":` to prevent `RuntimeError`.