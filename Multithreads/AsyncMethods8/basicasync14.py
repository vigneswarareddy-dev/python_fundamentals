import asyncio
async def hi(lock,name):
    async with lock:
        print("hi",name)
        await asyncio.sleep(1)
        print("bye",name)
async def main():
    lock=asyncio.Lock()
    await asyncio.gather(hi(lock,"vuig"),hi(lock,"fggd"))
asyncio.run(main()) 



#2
import asyncio
async def x(event):
    print("hudhd")
    await event.wait()
    print("dudh")
async def main():
    event=asyncio.Event()
    task=asyncio.create_task(x(event))
    await asyncio.sleep(2)
    print("hcxbhchcch")
    event.set()
    await task
asyncio.run(main())

