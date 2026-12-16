import asyncio
import time
import httpx

async def send_request(url, client, semaphore=None):
  if semaphore is None:
    response = await client.get(url)
  else:
    async with semaphore:
      response = await client.get(url)

  print(f"Статус: {response.status_code}")
    
async def main():
  requests_count = 10
  limit = 3

  url = "https://httpbin.org/delay/1"
  url_list = []

  for i in range(requests_count):
    url_list.append(url)

  semaphore = asyncio.Semaphore(limit)

  async with httpx.AsyncClient() as client:
    start_time = time.perf_counter()

    tasks = [send_request(url, client) for url in url_list]
    await asyncio.gather(*tasks)

    end_time = time.perf_counter()
    print(f"Час виконання {requests_count} запитів без семафору: {end_time - start_time:.2f} сек.")

    start_time = time.perf_counter()

    tasks = [send_request(url, client, semaphore)for url in url_list]
    await asyncio.gather(*tasks)

    end_time = time.perf_counter()
    print(f"Час виконання {requests_count} запитів з семафором (обмеження в {limit} запитів): {end_time - start_time:.2f} сек.")

if __name__ == "__main__":
  asyncio.run(main())