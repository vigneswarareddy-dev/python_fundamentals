import asyncio
async def worker():
    await asyncio.sleep(3)
    return "worker completed"
async def main():
    task=asyncio.create_task(worker())
    r=await asyncio.shield(task)
    print(r)
asyncio.run(main())


#2
import asyncio
async def download():
    print("download started")
    await asyncio.sleep(5)
    print("download completed")
async def main():
    try:
        task=asyncio.create_task(download())
        await asyncio.wait_for(asyncio.shield(task),timeout=2)
    except TimeoutError:
        print("no time")
    await task
asyncio.run(main())



#3
import asyncio
async def fetch_data():
    print("fetching started")
    await asyncio.sleep(4)
    return "data received"
async def main():
    try:
        task=asyncio.create_task(fetch_data())
        r=await asyncio.wait_for(asyncio.shield(task),timeout=1)    
    except TimeoutError:
        print("no time")
    r=await task
    print(r)
asyncio.run(main())



#4
import asyncio
async def worker():
    await asyncio.sleep(5)
    print("worker completed")
async def main():
    try:
        task=asyncio.create_task(worker())
        await asyncio.wait_for(asyncio.shield(task),timeout=1)
    except TimeoutError:
        print("no time")
    print(task.cancelled())
    await task
    print(task.done())
asyncio.run(main())
