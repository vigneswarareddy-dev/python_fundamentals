import time
from concurrent.futures import ThreadPoolExecutor
def x(name):
    print(f"hi i am {name}")
    time.sleep(2)
    print("bye everyone")
with ThreadPoolExecutor(max_workers=2) as executor:
    executor.submit(x,"vignesh")
    executor.submit(x,"ravi")


#2
from concurrent.futures import ThreadPoolExecutor
def add(x,y):
    print("addition:",x+y)
with ThreadPoolExecutor(max_workers=2) as executor:
    executor.submit(add,21)
    executor.submit(add,12)


#3
import time
from concurrent.futures import ThreadPoolExecutor
def print_number(x):
    print(f"task started :{x}")
    time.sleep(2)
    print(f"task completed :{x}")

with ThreadPoolExecutor(max_workers=3) as executor:
    executor.submit(print_number,1)
    executor.submit(print_number,2)
    executor.submit(print_number,3)



#4
from concurrent.futures import ThreadPoolExecutor
def square(x):
    print(f"square of {x} is",x*x)

with ThreadPoolExecutor(max_workers=2) as executor:
    f1=executor.submit(square,1)
    f2=executor.submit(square,2)
    f3=executor.submit(square,3)
    print(f1.result())
    print(f2.result())
    print(f3.result())



#5
import time
from concurrent.futures import ThreadPoolExecutor
def download_file(x):
    print("filename is:",x)
    time.sleep(2)
    print(f"Downloading {x}")
    time.sleep(1)
    print(f"{x} dowloaded successfully")

with ThreadPoolExecutor(max_workers=3) as executor:
    f1=executor.submit(download_file,"python")
    time.sleep(3)
    f2=executor.submit(download_file,"kfc")
    time.sleep(1)
    f3=executor.submit(download_file,"java")
    time.sleep(2)
    print(f1.result())
    print(f2.result())
    print(f3.result())
