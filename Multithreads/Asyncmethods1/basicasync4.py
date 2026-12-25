#1
import asyncio
async def welcome():
    print("welcome to python")
    await asyncio.sleep(2)
    print("lets learn async python")
asyncio.run(welcome())


#2
import asyncio
async def study():
    print("i am studying")
    await asyncio.sleep(3)
    print("study completed")
async def play():
    print("i am playing")
    await asyncio.sleep(2)
    print("playing completed")
async def main():
    await asyncio.gather(study(),play())
asyncio.run(main())


#3
import asyncio
async def study():
    print("i am studying")
    await asyncio.sleep(3)
    print("study completed")
async def play():
    print("i am playing")
    await asyncio.sleep(2)
    print("playing completed")
async def main():
    await study()
    await play()
asyncio.run(main())


#4
import asyncio
async def breakfast():
    print("eating food")
    await asyncio.sleep(2)
    print("completed food")
async def lunch():
    print("eating lunch")
    await asyncio.sleep(3)
    print("completed lunch")
async def dinner():
    print("eating dinner")
    await asyncio.sleep(1)
    print("dinner completed")
async def main():
    await asyncio.gather(breakfast(),lunch(),dinner())
asyncio.run(main())