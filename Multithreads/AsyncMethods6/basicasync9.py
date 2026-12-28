#1
import asyncio
async def tea():
    print("drinking tea")
    await asyncio.sleep(2)
    print("drank tea")
async def coffee():
    print("drinking coffee")
    await asyncio.sleep(3)
    print("drank coffee")
async def juice():
    print("drinking juice")
    await asyncio.sleep(1)
    print("drank juice")
async def main():
    t1=asyncio.create_task(tea())
    t2=asyncio.create_task(coffee())
    t3=asyncio.create_task(juice())
    done,pending=await asyncio.wait([t1,t2,t3],return_when=asyncio.ALL_COMPLETED)
    print("done:",len(done))
    print("pending:",len(pending))
asyncio.run(main())



#2
import asyncio
async def fast():
    print("fast task started")
    await asyncio.sleep(2)
    print("Fast task finished")
async def slow():
    print("slow task started")
    await asyncio.sleep(5)
    print("slow task finished")
async def main():
    t1=asyncio.create_task(fast())
    t2=asyncio.create_task(slow())
    done,pending=await asyncio.wait([t1,t2],return_when=asyncio.FIRST_COMPLETED)
    print("done:",len(done))
    print("pending:",len(pending))
    await asyncio.gather(*pending)
asyncio.run(main())



#3
import asyncio
async def task1():
    print("task1 started")
    await asyncio.sleep(4)
    print("task1 successful")
async def task2():
    print("task2 started")
    await asyncio.sleep(2)
    raise ValueError
async def task3():
    print("task3 started")
    await asyncio.sleep(5)
    print("task3 successful")
async def main():
    t1=asyncio.create_task(task1())
    t2=asyncio.create_task(task2())
    t3=asyncio.create_task(task3())
    done,pending=await asyncio.wait([t1,t2,t3],return_when=asyncio.FIRST_EXCEPTION)
    print("done:",len(done))
    print("pending:",len(pending))
asyncio.run(main())



#4
import asyncio
async def p1():
    print("first payment")
    await asyncio.sleep(3)
    print("1st successful")
async def p2():
    print("second payment")
    await asyncio.sleep(1)
    print("2nd successful")
async def p3():
    print("third payment")
    await asyncio.sleep(5)
    print("3rd successful")
async def main():
    t1=asyncio.create_task(p1())
    t2=asyncio.create_task(p2())
    t3=asyncio.create_task(p3())
    done,pending=await asyncio.wait([t1,t2,t3],return_when=asyncio.FIRST_COMPLETED)
    print("done:",len(done))
    print("pending:",len(pending))
    await asyncio.gather(*pending)
asyncio.run(main())