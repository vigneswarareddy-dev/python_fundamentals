#1
import asyncio
async def hi():
    print("hi how r u?")
    await asyncio.sleep(3)
    print("i am fine how abt u?")
asyncio.run(hi())


#2
import asyncio
async def well():
    print("good ..")
    await asyncio.sleep(2)
    print("lets eat together")
async def eat():
    print("food ready..")
    await asyncio.sleep(4)
    print("food completed")
async def main():
    await well()
    await eat()
asyncio.run(main())



#3
import asyncio
async def x():
    print("my x was good")
    await asyncio.sleep(3)
    print("she wasnt kill")
async def y():
    print("she was perfect")
    await asyncio.sleep(2)
    print("she not bad")
async def main():
    await asyncio.gather(x(),y())
asyncio.run(main())



#4
import asyncio
async def sum(a,b):
    print(a)
    print(b)
    await asyncio.sleep(3)
    print("sum:",a+b)
async def main():
    await sum(22,298)
asyncio.run(main())


#5
import asyncio
async def k():
    print("hidndn")
async def l():
    print("jfgifiu")
    await k()
    print("bcbcbb")
async def main():
    await l()
asyncio.run(main())