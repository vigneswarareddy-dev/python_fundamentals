#1
import threading 
import time
sem=threading.Semaphore(2)
def x(name):
    with sem:
        print(f"{name} task started")
        time.sleep(3)
        print(f"{name} task finished")
t1=threading.Thread(target=x,args=("t1",))
t2=threading.Thread(target=x,args=("t2",))
t3=threading.Thread(target=x,args=("t3",))
t4=threading.Thread(target=x,args=("t4",))
t1.start()
t2.start()
t3.start()
t4.start()


#2
import time
import threading
sem=threading.Semaphore(4)
def x():
    with sem:
        print("hello",threading.current_thread().name)
        time.sleep(2)
        print("you are a good boy")
threads=[]
for i in range(11):
    t=threading.Thread(target=x)
    threads.append(t)
    t.start()
for t in threads:
    t.join()


#3
import time
import threading
sem=threading.Semaphore(2)
def s():
    with sem:
        print("thread started")
        time.sleep(2)
        print("thread finished")
threads=[]
for i in range(5):
    t=threading.Thread(target=s)
    threads.append(t)
    t.start()
for t in threads:
    t.join()


#4
import time
import threading
sem=threading.Semaphore(3)
def f():
    with sem:
        print("downloading...")
        time.sleep(3)
        print("download completed")
th=[]
for i in range(6):
    t=threading.Thread(target=f)
    th.append(t)
    t.start()
for t in th:
    t.join()


#5
import time
import threading
sem=threading.Semaphore(2)
def g():
    sem.acquire()
    print("Inside critical section")
    time.sleep(2)
    print ("Leaving critical section")
    sem.release()
l=[]
for i in range(4):
    t=threading.Thread(target=g)
    l.append(t)
    t.start()
for t in l:
    t.join()