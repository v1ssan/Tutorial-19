"""
Using a Mutex (Lock)

In the previous exercise, threads were reading from a shared list.
But accessing shared data from multiple threads can cause problems.

In this exercise, you will protect shared data using a mutex.

Steps:

1 A shared list called numbers contains numbers from 1 to 20

2 A shared list called results will store the processed values

3 Create a threading.Lock() called lock [Already done for you.]

4 In the worker function:

    - Acquire the lock (lock.acquire())
    - If numbers list is empty, release the lock and stop
    - Otherwise remove a number from the list
    - Release the lock (lock.release())

5 Process the number outside the lock:
        square = n * n
        result = square + 10

6. Acquire the lock again to append the result to the  list

7. Create 4 worker threads

8. Start them and wait for them 

"""

import threading

numbers = list(range(1, 21))
results = []

lock = threading.Lock()


# you can copy your work from the previous exercise and modify it

def worker():
    # TODO:
    # acquire lock
    # safely remove number from numbers
    # release lock
    #
    # process number
    #
    # acquire lock
    # append result to results
    # release lock
    pass


threads = []

# TODO: create 4 threads
# TODO: start them
# TODO: join them

print("Results:", results)