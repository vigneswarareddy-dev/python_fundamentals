#1
import asyncio
async def task():
    print("task started")
    await asyncio.sleep(2)
    print("task completed")
async def main():
    await asyncio.wait_for(task(),timeout=5)
asyncio.run(main())


#2
import asyncio
async def download():
    print("download started..")
    await asyncio.sleep(5)
    print("downloaded")
async def main():
    try:
        await asyncio.wait_for(download(),timeout=2)
    except TimeoutError:
        print("time completed")
asyncio.run(main())


#3
import asyncio
async def fetch_data():
    print("fetching data")
    await asyncio.sleep(1)
    return "data fetched successfully"
async def main():
    try:
        res=await asyncio.wait_for(fetch_data(),timeout=3)
        print(res)
    except TimeoutError:
        print("no more time")
asyncio.run(main())



#4
import asyncio
async def worker():
    print("sleeping...")
    await asyncio.sleep(6)
    print("back to work")
async def main():
    task=asyncio.create_task(worker())
    try:
        await asyncio.wait_for(task,timeout=3)
    except TimeoutError:
        print("no more time")
asyncio.run(main())