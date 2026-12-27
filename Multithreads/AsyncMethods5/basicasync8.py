import asyncio
async def welcome():
    print("welcome")
    await asyncio.sleep(2)
    print("learning async python")
async def main():
    task=asyncio.create_task(welcome())
    await task
asyncio.run(main())


#2
import asyncio
async def fruits():
    print("apple")
    await asyncio.sleep(1)
    print("banana")
    await asyncio.sleep(1)
    print("mango")
async def colors():
    print("red")
    await asyncio.sleep(1)
    print("green")
    await asyncio.sleep(1)
    print("blue")
async def main():
    task1=asyncio.create_task(fruits())
    task2=asyncio.create_task(colors())
    await task1
    await task2
asyncio.run(main())


#3
import asyncio
async def square(x):
    print("x:",x)
    await asyncio.sleep(2)
    return "square:",x*x
async def main():
    task=asyncio.create_task(square(4))
    res=await task
    print(res)
asyncio.run(main())


#4
import asyncio
async def download():
    print("downloading...")
    await asyncio.sleep(4)
    print("downloaded")
async def process():
    print("processing")
    await asyncio.sleep(2)
    print("processed")
async def upload():
    print("uplaoding")
    await asyncio.sleep(3)
    print("uploaded")
async def main():
    t1=asyncio.create_task(download())
    t2=asyncio.create_task(process())
    t3=asyncio.create_task(upload())
    await t1
    await t2
    await t3
    print("all operations completed")
asyncio.run(main())