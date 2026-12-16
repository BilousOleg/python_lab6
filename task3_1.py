import asyncio
import random
import time

async def producer(q, consumers_count):
  for i in range(20):
    await q.put(f"Log message №{i + 1}")
    await asyncio.sleep(random.uniform(0.1, 0.3))
  
  for _ in range(consumers_count):
    await q.put(None)

async def consumer(q, consumer_id):
  processed_count = 0

  while True:
    task = await q.get()

    if task is None:
      print(f"[Consumer {consumer_id}] Ending work")
      q.task_done()
      break

    print(f"[Consumer {consumer_id}] Working on {task}")
    await asyncio.sleep(0.5)

    processed_count += 1
    q.task_done()

  return processed_count

async def main():
  queue = asyncio.Queue()
  consumers_count = 2

  start_time = time.perf_counter()

  consumers = [
    asyncio.create_task(consumer(queue, i + 1))
    for i in range(consumers_count)
  ]

  await producer(queue, consumers_count)
  await queue.join()

  results = await asyncio.gather(*consumers)

  end_time = time.perf_counter()

  print("\n--- RESULTS ---")
  print(f"Total messages: {sum(results)}")

  for i, count in enumerate(results):
    print(f"Consumer {i + 1} processed: {count}")

  print(f"Execution time: {end_time - start_time:.2f} seconds")


if __name__ == "__main__":
  asyncio.run(main())