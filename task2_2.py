import time
import asyncio

def heavy_computation(data):
  print("[Завдання] Початок важкого обчислення...")
  time.sleep(5)
  print("[Завдання] Обчислення завершено!")

async def async_monitor():
  while True:
    print("[Система] Працюю стабільно, потік не заблоковано...")
    await asyncio.sleep(0.5)


async def main():
    monitor_task = asyncio.create_task(async_monitor())

    print("--- ВАРІАНТ 1: БЕЗ to_thread ---")

    heavy_computation("test")

    await asyncio.sleep(2)

    print("\n--- ВАРІАНТ 2: З to_thread ---")
    await asyncio.to_thread(heavy_computation, "test")

    await asyncio.sleep(2)

    monitor_task.cancel()


if __name__ == "__main__":
  asyncio.run(main())
