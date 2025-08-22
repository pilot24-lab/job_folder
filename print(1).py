# Условие задачи
# дан список из 1 миллиона URL, которые требуется опросить
# каждый запрос возвращает несколько значений item_id
# с полученными данными необходимо провести опрос трёх независимых сервисов
# из ответов этих сервисов, следует сформировать итоговое значение с использованием функции business_logic
# все результаты следует сохранить в итоговый список
from typing import List
import asyncio
import aiohttp


# format: url, request_data
# sample size: 10**6
requests_samples = [
  ('http://some-service/getItems/', {'user_id': 100}),  # вернет {'item_ids': [1, 2, 3]}
  ('http://some-service/getItems/', {'user_id': 101}),
    ...
]

service_1_url = 'http://service1/fillItems/'
service_2_url = 'http://service2/scoreItems/'
service_3_url = 'http://service3/logItems/'

async def business_logic(service1_response, service2_response, service3_response) -> dict:
    # эта функция не делает сетевых вызовов, только обрабатывает ответы
    # считайте, что она уже написана
    return {}

async def fetch(sesion, url):
    async with sesion.get(url) as response:
        res = await response.json()
        return res

async def fetch_request(url, session):
    async with session.get(url) as response:
        result_url = await response.json()

    

    task1 = asyncio.create_task(fetch(session, service_1_url))
    task2 = asyncio.create_task(fetch(session, service_2_url))
    task3 = asyncio.create_task(fetch(session, service_3_url))

    check_res = await asyncio.gather(task1, task2, task3)
    



    business_logic(check_res)


'''
# схема
1. ('http://some-service/getItems/', {'user_id': 100}) -> # вернет item_ids: [1, 2, 3]
2. в любом порядке и независимо опрашиваем service_1-2-3_url с item_ids
3. собираем результат при помощи business_logic
4. вы великолепны! повторить миллион раз.
'''
def gather_data(requests: List[tuple]) -> List[dict]:
    # YOUR CODE HERE
    tasks = [fetch_request(url) for url in requests]

    results = asyncio.gather(*tasks)
    return results
