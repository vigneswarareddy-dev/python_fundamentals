#1
import time
import threading
def g1():
    print("hello student")
    time.sleep(3)
    print("welcome student")
t1=threading.Thread(target=g1)
t1.start()
t1.join()
print("bye student")


#2
import time
import threading
def nums():
    for i in range(1,6):
        print(i)
        time.sleep(1)
def num():
    for j in range(6,11):
        print(j)
        time.sleep(1)
t1=threading.Thread(target=nums)
t2=threading.Thread(target=num)
t1.start()
t2.start()
t1.join()
t2.join()
print("all completed")


#3
import threading
import time
def t():
    print("thread started")
    time.sleep(5)
    print("thread finished")
t1=threading.Thread(target=t)
t1.start()
print(t1.is_alive())
t1.join()
print(t1.is_alive())


#4
import time
import threading
def a():
    print("apple")
    time.sleep(2)
def b():
    print("banana")
    time.sleep(4)
def o():
    print("orange")
    time.sleep(6)
t1=threading.Thread(target=a)
t2=threading.Thread(target=b)
t3=threading.Thread(target=o)
t1.start()
t2.start()
t3.start()
print(t1.is_alive())
print(t2.is_alive())
print(t3.is_alive())
t1.join()
t2.join()
t3.join()
print("programs completed")