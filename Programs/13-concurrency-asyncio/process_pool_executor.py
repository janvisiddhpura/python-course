# processpoolexecutor: it creates a pool of separate worker processes to run CPU-heavy tasks in true parallel across multiple CPU cores.

from concurrent.futures import ProcessPoolExecutor
import math
import time

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

def main():
    
    # as multiprocessing only becomes faster when the actual CPU work outweighs the startup code, the replacing the list with massive numbers
    
    # num_list = [103, 123, 265, 289, 389, 788, 877, 977, 990]
    num_list = [
        112272535095293, 
        112582705942171, 
        112272535000522, 
        115280095190773, 
        115797848077099, 
        109972689928539
    ]

    t1 = time.time()
    print("Checking numbers with single process")
    for i in range(len(num_list)):
        print(f"{num_list[i]} is prime:",is_prime(num_list[i]))
    t2 = time.time()
    print(f"Single Process Code Took: {t2-t1} seconds")

    t1 = time.time()
    print("Checking numbers with Multiprocess")
    # automatically uses all available CPU cores if max_workers is omitted
    with ProcessPoolExecutor() as executor:
        results = executor.map(is_prime, num_list)
        for num, result in zip(num_list, results):
            print(f"{num} is prime: {result}")
    t2 = time.time()
    print(f"Multiprocess Code Took: {t2-t1} seconds")

# required step to prevent infinite process spawning
if __name__ == "__main__":
    main()