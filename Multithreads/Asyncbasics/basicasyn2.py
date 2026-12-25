#1
import time
def task1():
    print("eat apple")
    time.sleep(2)
    print("drink water")
def task2():
    print("do shit")
    time.sleep(3)
    print("take bath")
def task3():
    print("sleep rest")
    time.sleep(1)
    print("deep..")
task1()
task2()
task3()



#2
import asyncio
import time
async def task1():
    print("eat apple")
    await asyncio.sleep(2)
    print("drink water")
async def task2():
    print("do shit")
    await asyncio.sleep(3)
    print("take bath")
async def task3():
    print("sleep rest")
    await asyncio.sleep(1)
    print("deep..")
async def main():
    await asyncio.gather(task1(),task2(),task3())
asyncio.run(main())



#3
import asyncio
async def download_image():
    print("downloading image...")
    await asyncio.sleep(4)
    print("image downloaded")
async def download_video():
    print("downloading video...")
    await asyncio.sleep(3)
    print("video downloaded")
async def download_pdf():
    print("downloading pdf...")
    await asyncio.sleep(1)
    print("pdf downloaded")
async def main():
    await asyncio.gather(download_image(),download_video(),download_pdf())
asyncio.run(main())


#4
import asyncio
async def nums():
    for i in range(1,6):
        print("number:",i)
        await asyncio.sleep(1)
async def letters():
    for i in "abcde":
        print("letter:",i)
        await asyncio.sleep(1)
async def main():
    await asyncio.gather(nums(),letters())
asyncio.run(main())
