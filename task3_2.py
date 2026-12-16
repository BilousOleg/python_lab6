import multiprocessing
import time
import os

def is_prime(n):
  if n < 2:
    return False

  for i in range(2, int(n ** 0.5) + 1):
    if n % i == 0:
      return False
  return True

def worker(start, end, queue):
  pid = os.getpid()
  count = 0

  for n in range(start, end + 1):
    if is_prime(n):
      queue.put((pid, n))
      count += 1

  queue.put((pid, None, count))

def main():
  processes_count = 4
  queue = multiprocessing.Queue()
  processes = []

  chunk_size = (1000000 - 1) // processes_count
  start = 2

  for i in range(processes_count):
    end = start + chunk_size - 1

    if i == processes_count - 1:
      end = 1000000

    process = multiprocessing.Process(
      target=worker,
      args=(start, end, queue)
    )

    processes.append(process)
    start = end + 1

  start_time = time.perf_counter()

  for process in processes:
    process.start()

  total_count = 0
  process_counts = {}

  finished = 0

  while finished < processes_count:
    result = queue.get()

    if len(result) == 2:
      total_count += 1
    else:
      pid, _, count = result
      process_counts[pid] = count
      finished += 1

  for process in processes:
    process.join()

  print("\n--- RESULTS ---")
  print(f"Total primes found: {total_count}")

  for pid, count in process_counts.items():
    print(f"Process {pid}: {count} primes")

  end_time = time.perf_counter()

  print(f"Execution time: {end_time - start_time:.2f} seconds")

  queue.close()

if __name__ == "__main__":
  main()