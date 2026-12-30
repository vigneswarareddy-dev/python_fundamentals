#1
import asyncio
async def worker(semaphore,name):
    async with semaphore:
        print(name,"starts work")
        await asyncio.sleep(2)
        print(name,"finishes work")
async def main():
    semaphore=asyncio.Semaphore(2)
    tasks=[]
    for i in range(1,5):
        task=asyncio.create_task(worker(semaphore,f"worker {i}"))
        tasks.append(task)
    await asyncio.gather(*tasks)
asyncio.run(main())


#2
import asyncio
async def download(semaphore,name):
    async with semaphore:
        print(name,"started")
        await asyncio.sleep(3)
        print(name,"completed")

async def main():
    semaphore=asyncio.Semaphore()
    tasks=[]
    for i in range(1,6):
        task=asyncio.create_task(download(semaphore,f"download {i}"))
        tasks.append(task)
    await asyncio.gather(*tasks)
asyncio.run(main())