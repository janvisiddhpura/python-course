# threadpoolexecutor: it's built-in python manager that creates a fixed group/pool of reusable worker threads to run multiple tasks concurrently without managing each thread manually.
# no need to create and allocate space to threads
import time
from concurrent.futures import ThreadPoolExecutor

# indicates some task being done
def fun1(seconds):
    print(f"Sleeping for {seconds} seconds")
    time.sleep(seconds)
    return seconds

def thread_pool_executer():
    with ThreadPoolExecutor() as executor:
        # 1. following will run concurrently without creating new threads
        # future = executor.submit(fun1, 3)
        # future = executor.submit(fun1, 2)
        # future = executor.submit(fun1, 4)
        # print(future.result())
        # print(future.result())
        # print(future.result())

        # 2. this'll also execute concurrently and provide list values to functions
        lst = [3, 5, 1, 18, 9]
        results = executor.map(fun1, lst)
        for result in results:
            print(result)

thread_pool_executer()