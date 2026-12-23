from concurrent.futures import ThreadPoolExecutor
import time

def task(number):
    print(f"Task {number} started")
    time.sleep(2)
    print(f"Task {number} completed")
    return number * 10

with ThreadPoolExecutor(max_workers=3) as executor:

    results = executor.map(task, [1, 2, 3, 4, 5])

    for result in results:
        print(result)