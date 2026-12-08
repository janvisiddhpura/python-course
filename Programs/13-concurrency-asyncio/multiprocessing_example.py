# multiprocessing: it's a built-in module to run multiple independent python processes at the exact same time across different CPU cores.

import multiprocessing
import requests

def downloadFile(url, name):
    print(f"Started Downloading {name}")
    response = requests.get(url)
    open(f"files/file{name}.jpg", "wb").write(response.content)
    print(f"Finished Downloading {name}")

if __name__ == "__main__":
    url = "https://wallpaper.forfun.com/fetch/29/299324c754988563aa65ebb0a7d5d22a.jpeg"
    pros = []
    for i in range(17):     
        # downloadFile(url, i)
        p = multiprocessing.Process(target=downloadFile, args=[url, i])
        p.start()
        pros.append(p)

    for p in pros:
        p.join()