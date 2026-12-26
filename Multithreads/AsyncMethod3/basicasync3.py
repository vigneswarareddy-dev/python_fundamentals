#1
import asyncio
async def hi():
    print("hello guys")
    print("welcome back<<")
asyncio.run(hi())


#2
import asyncio
async def welcome():
    print("welcome to india")
    await asyncio.sleep(3)
    print("where u want to go")
asyncio.run(welcome())


#3
import asyncio
async def nums():
    for i in range(5):
        print("n:",i)
        await asyncio.sleep(1)
async def let():
    for i in "aeiou":
        print("l:",i)
        await asyncio.sleep(1)
async def main():
    await nums()
    await let()
asyncio.run(main())




#4
import asyncio
async def num():
    for i in range(5):
        print(i)
        await asyncio.sleep(1)
async def l():
    for i in "aeiou":
        print(i)
        await asyncio.sleep(1)
async def main():
    await asyncio.gather(num(),l())
asyncio.run(main())
