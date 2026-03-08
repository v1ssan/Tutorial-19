"""
You are given a list of text files. Each file contains many words.

Your task is to use Python threads to count the number of words in each file SIMULTANEOUSLY.

Steps:
1 Complete the function count_words
   - It should open the file
   - Count how many words are inside
   - Print the result like: "file1.txt -> 532 words"

2 Create a thread for each file in the list

3 Start all the threads

4 Wait for all threads to finish using .join()

Bonus:
Measure how long the program takes with and without threading
"""

import threading

files = [
    "file1.txt",
    "file2.txt",
    "file3.txt",
    "file4.txt",
]

def count_words(filename):
    # TODO: open file
    # TODO: count words
    # TODO: print result
    pass


threads = []

# TODO: create a thread for each file
# TODO: start the threads
# TODO: join the threads