import time
import requests


def main():
    sites = [
        "https://www.jython.org",
        "http://olympus.realpython.org/dice",
    ] * 10
    start_time = time.perf_counter()
    download_all_sites(sites)
    duration = time.perf_counter() - start_time
    print(f"Download for {len(sites)} took {duration} seconds")

def download_site(url, session):
    with session.get(url) as response:
        print(f"Read {len(response.content)} bytes from {url}")

def download_all_sites(sites):
    with requests.Session() as session:
        # get each individual site
        for url in sites:
            download_site(url, session)

if __name__ == "__main__":
    # calling the main function
    main()
