import threading
import time

done = False

def worker():
    counter = 0
    while not done:
        time.sleep(1)
        counter += 1
        print(counter)

# 3. start the worker in a seperate thread
threading.Thread(target=worker).start()

# worker()

# 4. can make it daemon thread to exit the thread even when there is some other condition (while True) at the worker
# - daemon thread will keep running until any single script runs
# - it'll exit as soon as the main thread exits
# threading.Thread(target=worker, daemon=True).start()

# 1. following both statements will not execute as the worker called before it
# 2. for that to have both run in parallel, use threading and the method will be started via a thread
input("Press enter to quit\n")
done = True