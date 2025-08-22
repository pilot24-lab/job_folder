import asyncio
import aiohttp
from time import time

async def get_weater(session, params, url, city):
    async with session.get(url = url, params = params) as rensponse:
        weather_json = await rensponse.json()
        return f'{city}: {weather_json["weather"][0]["main"]}'

async def main(cities_):
    tasks = []
    url = f'http://api.openweathermap.org/data/2.5/weather'
    params = {'q' : None, 'APPID': '2a4ff86f9aaa70041ec8e82db64abf56'}

    async with aiohttp.ClientSession() as session:
        for city in cities_:
            params['q'] = city
            tasks.append(asyncio.create_task(get_weater(session=session, params=params, url=url, city=city)))

        res = await asyncio.gather(*tasks)
    
    for i in res:
        print(i)
        

cities = ['Moscow', 'St. Petersburg', 'Rostov-on-Don', 'Kaliningrad', 'Vladivostok',
          'Minsk', 'Beijing', 'Delhi', 'Istanbul', 'Tokyo', 'London', 'New York']

if __name__ == '__main__':
    t0 = time()
    asyncio.run(main(cities))
    print(time() - t0)