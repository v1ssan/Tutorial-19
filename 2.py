"""
We want to process a list of numbers using multiple threads.

Each number should go through a small "pipeline":
    number -> square it -> add 10 -> print the result

Example:
3 -> (3*3) + 10 = 19

Your task is to create multiple worker threads that take numbers from a shared list and process them.

Steps:

1 A list called numbers contains values from 1 to 20.

2 Implement the function worker()

3 Inside the worker:
    - While there are still numbers in the list

    - Take a number from the list using .pop()

    - Compute:
        square = n * n
        result = square + 10

    - Print:
        <n> -> <result>

4 Create 4 worker threads

5 Start all the threads

6 Wait for all threads to finish 


"""

import threading

numbers = list(range(1, 21))


def worker():
    # TODO:
    # while there are numbers left in the list
    # pop one number
    # compute square and add 10
    # print result
    pass


threads = []

# TODO: create 4 threads running worker()
# TODO: start them
# TODO: join them