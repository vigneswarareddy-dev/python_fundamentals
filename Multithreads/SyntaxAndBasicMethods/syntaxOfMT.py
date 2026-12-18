#1basic
import threading
def hello():
    print("hello every one")
t1=threading.Thread(target=hello)
t1.start()


#2exmples
import threading
def hello1():
    print("hello every teacher")
def hello2():
    print("hello every student")
t1=threading.Thread(target=hello1)
t2=threading.Thread(target=hello2)
t1.start()
t2.start()


#3
import time
print("hello")
time.sleep(1)
print("welcome")


#4
import time
import threading
def g1():
    print("hello 1")
    time.sleep(0.1)
    print("bye 1")
def g2():
    print("hello 2")
    time.sleep(0.1)
    print("bye 2")
t1=threading.Thread(target=g1)
t2=threading.Thread(target=g2)
t1.start()
t2.start()


#4
import threading
import time
time.sleep(3)
def first():
    for i in range(1,6):
        print(i)
t1=threading.Thread(target=first)
t1.start()


#5
import threading
import time
time.sleep(3)
def even():
    for x in range(11):
        if x%2==0:
            print(x)
            time.sleep(1)
def odd():
    for x in range(11):
        if x%2!=0:
            print(x)
            time.sleep(1)
t1=threading.Thread(target=even)
t2=threading.Thread(target=odd)
t1.start()
t2.start()


#6
import threading
import time
time.sleep(4)
def tas1():
    print("python started")
    time.sleep(2)
    print("python completed")
def tas2():
    print("java started")
    time.sleep(2)
    print("java completed")
def tas3():
    print("javascript started")
    time.sleep(2)
    print("java completed")
t1=threading.Thread(target=tas1)
t2=threading.Thread(target=tas2)
t3=threading.Thread(target=tas3)
t1.start()
t2.start()
t3.start()
    