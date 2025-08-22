import asyncio
import aiohttp
from time import time

def write_img(data):
    filename = f'file-{int(time()* 1000)}.png'
    with open(filename, 'wb') as file:
        file.write(data)

async def fetch_content(url, session):
    async with session.get(url) as response:
        data = await response.read()
        write_img(data)

async def main():
    url = f'https://placeholder.apptor.studio/200/200/product1.png'

    tasks = []

    async with aiohttp.ClientSession() as session:
        for i in range(10):
            task = asyncio.create_task(fetch_content(url, session))
            tasks.append(task)

        await asyncio.gather(*tasks)

if __name__ == '__main__':
    t0 = time()
    asyncio.run(main())
    print(time()-t0)

