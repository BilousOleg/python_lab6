import asyncio
import httpx
import time

async def check_resource(client, name, url):
  print(f"--- Перевірка ресурсу {name} почалася ---")
  response = await client.get(url)
  print(f"--- Ресурс {name} перевірено (Статус: {response.status_code})---")
  return f"Дані від {name}"

async def main():
  url = "https://httpbin.org/delay/1"

  async with httpx.AsyncClient() as client:
    start_time = time.perf_counter()
  
    await check_resource(client, "Server_1", url)
    await check_resource(client, "Server_2", url)
    await check_resource(client, "Server_3", url)
    
    end_time = time.perf_counter()
    print(f"Загальний час ПОСЛІДОВНОГО виконання: {end_time - start_time:.2f} секунд")

    start_time = time.perf_counter()

    await asyncio.gather(*[check_resource(client, name, url) for name in ["Server_1", "Server_2", "Server_3"]])
    
    end_time = time.perf_counter()
    print(f"Загальний час ОДНОЧАСНОГО виконання: {end_time - start_time:.2f} секунд")

    # Час одночасного виконання запитів буде меншим, оскільки очікування
    # відповіді від кожного сервера відбувається паралельно, а не послідовно.
    # Таким чином, час очікування трьох запитів не додається один до одного,
    # а перекривається.

if __name__ == "__main__":
  asyncio.run(main())