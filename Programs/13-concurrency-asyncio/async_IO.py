# async-await: it means that the function is asynchronous and can be paused and resumed, allowing other tasks to run in the meantime. 
# This is useful for I/O-bound operations, such as network requests or file reading/writing, where waiting for a response can take time.

import asyncio
import requests

async def function1():
    print("function 1")
    URL = "https://wallpaperaccess.com/full/43867.jpg"
    response = requests.get(URL)
    open("nature1.jpg", "wb").write(response.content)    

async def function2():
    print("function 2")
    URL = "https://wallpapers.com/images/featured/4k-oaax18kaapkokaro.jpg"
    response = requests.get(URL)
    open("nature2.jpg", "wb").write(response.content)    
    return "Nature2"

async def function3():
    print("function 3")
    URL = "https://wallpaper.forfun.com/fetch/29/299324c754988563aa65ebb0a7d5d22a.jpeg"
    response = requests.get(URL)
    open("nature3.jpeg", "wb").write(response.content)    

async def main():
    L = await asyncio.gather(
        function1(),
        function2(),
        function3()
    )
    print(L)

asyncio.run(main())