import threading
import time

# indicaes some task being done
def fun1(seconds):
    print(f"Sleeping for {seconds} seconds")
    time.sleep(seconds)

# without using thread following 3 steps executes one-by-one.
time1 = time.perf_counter()
print("Normal execution:")
fun1(4)
fun1(2)
fun1(1)
# calculating time
time2 = time.perf_counter()
print("Execution time:",time2 - time1)

# following will execute concurrently
t1 = threading.Thread(target=fun1, args=[4])
t2 = threading.Thread(target=fun1, args=[2])
t3 = threading.Thread(target=fun1, args=[1])

print("MultiThreading:")
t1.start()
t2.start()
t3.start()

# to wait until previous thread is bing completed
# t1.join()
# t2.join()
# t3.join()

# calculating time
time3 = time.perf_counter()
print("Execution time:",time3 - time2)
