import asyncio
import os
import time

async def recursive_search(path, extension, stop_event, results):
  """
  Рекурсивно шукає файли.
  results - список, куди додаються знайдені шляхи.
  """
  print(f"[Пошук] Розпочато сканування: {path}")

  for root, dirs, files in os.walk(path):
    if stop_event.is_set():
      print("[Пошук] Отримано сигнал зупинки. Перериваємося...")
      break

    for file in files:
      if file.endswith(extension):
        full_path = os.path.join(root, file)
        results.append(full_path)

    await asyncio.sleep(0.01)

async def user_control(stop_event):
  """
  Корутина для взаємодії з користувачем.
  Має чекати на введення команди 'stop'.
  """

  while True:
    command = await asyncio.to_thread(input, "Введіть команду: ")

    if command.strip().lower() == "stop":
      stop_event.set()
      break

async def main():
  stop_event = asyncio.Event()
  found_files = []
  # C:\\Windows
  # /etc
  search_path = "C:\\Windows"
  extension = ".dll"

  start_time = time.perf_counter()

  result = asyncio.create_task(
    recursive_search(search_path, extension, stop_event, found_files)
  )

  await user_control(stop_event)
  await result

  end_time = time.perf_counter()

  print(f"\n--- РЕЗУЛЬТАТИ ---")
  print(f"Знайдено файлів: {len(found_files)}")
  print(f"Час роботи: {end_time - start_time:.2f} сек.")

  for file in found_files[:5]:
    print(file)

if __name__ == "__main__":
  asyncio.run(main())
