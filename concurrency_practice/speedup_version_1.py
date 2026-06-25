import time
import requests
import threading
from concurrent.futures import ThreadPoolExecutor

thread_local = threading.local()

def main():
    sites = [
        "https://www.jython.org",
        "http://olympus.realpython.org/dice",
    ] * 10
    start_time = time.perf_counter()
    download_all_sites(sites)
    duration = time.perf_counter() - start_time
    print(f"Download for {len(sites)} took {duration} seconds")

def download_site(url):
    thread_session = get_session_for_thread()
    with thread_session.get(url) as response:
        print(f"Read {len(response.content)} bytes from {url}")

def download_all_sites(sites):
    with ThreadPoolExecutor(max_workers=5) as executor:
        executor.map(download_site, sites)

def get_session_for_thread():
    if not hasattr(thread_local, "session"):
        thread_local.session - requests.Session()
    return thread_local.session

if __name__ == "__main__":
    # calling the main function
    main()

