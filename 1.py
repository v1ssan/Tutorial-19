"""
You need to fetch data from multiple URLs.

1 Implement the function fetch_url
   - It should download the webpage using requests.get()
   - Print: "Downloaded <url> (size: XXX bytes)"

2 Create a thread for each URL

3 Start all threads.

4 Wait for them all to finish using .join()

The goal is to download all webpages concurrently to make the program faster!

Bonus:
Add timing with time.perf_counter() to compare threaded vs non threaded versions
"""

import threading
import requests

urls = [
    "https://yahoo.com",
    "https://httpbin.org/delay/2",
    "https://www.python.org",
    "https://www.wikipedia.org",
]

def fetch_url(url):
    # TODO: request the page
    # TODO: print the size of the content
    pass


threads = []

# TODO: create threads for each URL

# TODO: start them

# TODO: join them (i.e wait for all threads to end)