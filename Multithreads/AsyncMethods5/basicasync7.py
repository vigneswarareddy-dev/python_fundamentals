#1
import asyncio
async def t():
    print("fhdbhjfj")
    await asyncio.sleep(2)
    print("hchf")
async def main():
    print("hhh")
    await t()
    print("sss")
asyncio.run(main())



#2
import asyncio
async def x():
    print("hfhf")
    await asyncio.sleep(3)
    print("tete")
async def main():
    task=asyncio.create_task(x())
    print("hello")
    await task
    print("bye")
asyncio.run(main())


#3
import asyncio
async def a():
    print("hello")
    await asyncio.sleep(2)
    print("how r u")
async def b():
    print("whats going")
    await asyncio.sleep(2)
    print("good ?")
async def main():
    task1=asyncio.create_task(a())
    task2=asyncio.create_task(b())
    print("wellcome")
    await task1
    await task2
    print("thank u")
asyncio.run(main())



#4
import asyncio
async def t1():
    print("hi vignesh")
    await asyncio.sleep(2)
    print("how r u")
async def t2():
    print("hi vigsh")
    await asyncio.sleep(2)
    print("how r u")
async def t3():
    print("hi vnesh")
    await asyncio.sleep(2)
    print("how r u")
async def main():
    task1=asyncio.create_task(t1())
    task2=asyncio.create_task(t2())
    task3=asyncio.create_task(t3())
    print("hello everyone")
    await task1
    await task2
    await task3
    print("ok byeee")
asyncio.run(main())