#1
import time
import threading
b=threading.Barrier(2)
def x():
    print("work started")
    b.wait()
    print("work finished")
t1=threading.Thread(target=x)
t2=threading.Thread(target=x)
t1.start()
t2.start()
time.sleep(3)
t1.join()
t2.join()
print("total work finished")


#2
import time
import threading
b=threading.Barrier(2)
def x():
    print("ready")
    b.wait()
    print("started")
t1=threading.Thread(target=x)
t2=threading.Thread(target=x)
t1.start()
t2.start()
time.sleep(3)
t1.join()
t2.join()
print("completed")


#3
import time
import threading
b=threading.Barrier(3)
def x(n):
    print(n)
    b.wait()
    print("task started")
t1=threading.Thread(target=x,args=(1,))
t2=threading.Thread(target=x,args=(2,))
t3=threading.Thread(target=x,args=(3,))
t1.start()
t2.start()
t3.start()
time.sleep(3)
t1.join()
t2.join()
t3.join()
print("total work finished")


#4
import time
import threading
b=threading.Barrier(3)
def x(n):
    print(n,"sleeping")
    b.wait()
    print("all workers are ready")
t1=threading.Thread(target=x,args=(1,))
t2=threading.Thread(target=x,args=(2,))
t3=threading.Thread(target=x,args=(3,))
t1.start()
time.sleep(2)
t2.start()
time.sleep(4)
t3.start()
time.sleep(1)
t1.join()
t2.join()
t3.join()
