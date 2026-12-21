#1
import threading
val=0
lock=threading.Lock()
def x():
    global val 
    with lock:
        val+=12
        print(val)
t1=threading.Thread(target=x)
t2=threading.Thread(target=x)
t3=threading.Thread(target=x)
t1.start()
t2.start()
t3.start()


#2
import threading
bal=10000
lock=threading.Lock()
def x():
    global bal
    with lock:
       bal-=100
       print(bal)
t1=threading.Thread(target=x)
t2=threading.Thread(target=x)
t3=threading.Thread(target=x)
t1.start()
t2.start()
t3.start()


#3
import threading
count=0
lock=threading.Lock()
def x():
    global count
    with lock:
        for i in range(200):
            count+=1
t1=threading.Thread(target=x)
t2=threading.Thread(target=x)
t3=threading.Thread(target=x)
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print("result:",count)


#4
import threading 
lock=threading.Lock()
balance=10000
def c():
    global balance
    with lock:
        balance-=1000
        print("amount left:",balance)
t1=threading.Thread(target=c)
t2=threading.Thread(target=c)
t3=threading.Thread(target=c)
t4=threading.Thread(target=c)
t5=threading.Thread(target=c)
t1.start()
t2.start()
t3.start()
t4.start()
t5.start()
t1.join()
t2.join()
t3.join()
t4.join()
t5.join()
print("final balance:",balance)


#5
import threading
lock=threading.RLock()
def x1():
    with lock:
        print("i am vignesh")
        x2()
def x2():
    with lock:
        print("i am a student")
t1=threading.Thread(target=x1)
t1.start()
t1.join()
print("thank you")

