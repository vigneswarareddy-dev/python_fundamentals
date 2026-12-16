#1
import threading
def hi():
    print("hi user")
t1=threading.Thread(target=hi,name="thread1")
t1.start()
print(t1.name)


#2
import threading
def hi():
    print("hi user")
t1=threading.Thread(target=hi,name="thread1")
t1.start()
t1.name="thread2"
print(t1.name)


#3
import threading
def welcome():
    print(threading.current_thread())
    print("welcome student")
t1=threading.Thread(target=welcome,name="t1")
t1.start()


#4
import threading
def welcome():
    print(threading.current_thread().name)
    print("welcome student")
t1=threading.Thread(target=welcome,name="t1")
t1.start()


#5
import threading
def hello():
    print("currently running:",threading.current_thread().name)
t1=threading.Thread(target=hello,name="t111")
t1.start()


#6
import threading
import time
def int():
    print("i have integers")
    time.sleep(4)
def flt():
    print("i have floats")
    time.sleep(4)
t1=threading.Thread(target=int)
t2=threading.Thread(target=flt)
t3=threading.Thread(target=int)
t1.start()
t2.start()
t3.start()
print(threading.active_count())
t1.join()
t2.join()
t3.join()
print(threading.active_count())


