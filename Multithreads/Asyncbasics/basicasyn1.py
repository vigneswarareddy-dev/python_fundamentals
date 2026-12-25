#1 synchronous
import time
def t1():
    print("hi , how r u")
    time.sleep(3)
    print("i am fine abt u")
def t2():
    print("i am doing this")
    time.sleep(4)
    print("like should we hangout")
    print("ok bye im busy...")
t1()
t2()


#2 Asynchronous
import asyncio
async def f1():
    print("hello everyone")
    await asyncio.sleep(3)
    print("how are u all")
async def f2():
    print("hello students")
    await asyncio.sleep(3)
    print("are u guys fine")
async def main():
    await asyncio.gather(f1(),f2())
asyncio.run(main())


#3
import asyncio
async def see():
    print("first see a girl")
    await asyncio.sleep(4)
    print("next propose her")
async def gay():
    print("first see a boy")
    await asyncio.sleep(3)
    print("directly love him")
async def teacher():
    print("see a beautiful teacher")
    await asyncio.sleep(2)
    print("kidnap him/her as your preference")
async def main():
    await asyncio.gather(see(),gay(),teacher())
asyncio.run(main())


#4
import asyncio
async def even():
    for i in range(11):
        if i%2==0:
            print("even no.:",i)
            await asyncio.sleep(3)
async def odd():
    for i in range(11):
        if i%2!=0:
            print("odd no.:",i)
            await asyncio.sleep(3)
async def main():
    await asyncio.gather(even(),odd())
asyncio.run(main())



