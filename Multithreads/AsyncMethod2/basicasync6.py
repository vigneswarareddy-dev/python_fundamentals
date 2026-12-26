#1
import asyncio
async def greet():
    print("good morning")
    await asyncio.sleep(3)
    print("have a nice day")
asyncio.run(greet())


#2
import asyncio
async def multiply(a,b):
    print(a)
    print(b)
    await asyncio.sleep(2)
    return a*b
async def main():
    res=await multiply(12,37)
    print(res)
asyncio.run(main())



#3
import asyncio
async def n():
    for i in range(1,6):
        print(i)
        await asyncio.sleep(1)
async def l():
    for i in "abcde":
        print(i)
        await asyncio.sleep(1)
async def main():
    await n()
    await l()
asyncio.run(main())



#4
import asyncio
async def login():
    print("login started")
    await asyncio.sleep(2)
    print("login successful")
async def dashboard():
    print("opening dashboard")
    await login()
    print("dashboard opened")
asyncio.run(dashboard())