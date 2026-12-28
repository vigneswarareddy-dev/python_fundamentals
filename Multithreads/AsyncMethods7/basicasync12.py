import asyncio
async def main():
    queue=asyncio.Queue()
    for i in ["a","b","m","o"]:
        await queue.put(i)
        print(queue.qsize())
        print(await queue.get())
    print(queue.qsize())
asyncio.run(main())


#2
import asyncio
async def main():
    queue=asyncio.Queue()
    await queue.put("john")
    await queue.put("david")
    await queue.put("alex")
    print(await queue.get())
    print(await queue.get())
    print(await queue.get())
asyncio.run(main())


#3
import asyncio
async def main():
    queue=asyncio.Queue()
    await queue.put("job1")
    await queue.put("job2")
    await queue.put("job3")
    print("processing",await queue.get())
    queue.task_done()
    print("processing",await queue.get())
    queue.task_done()
    print("processing",await queue.get())
    queue.task_done()
    print("completed")
    await queue.join()
asyncio.run(main())


