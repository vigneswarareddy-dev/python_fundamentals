#1
import threading
lock=threading.RLock()
def function1():
    with lock:
        print("inside function1")
        function2()
def function2():
    with lock:
        print("inside function2")
t1=threading.Thread(target=function1)
t1.start()
t1.join()



#2
import threading
lock=threading.RLock()
def one():
    with lock:
        two()
def two():
    with lock:
        three()
def three():
    with lock:
        print("all functions completed")
t1=threading.Thread(target=one)
t1.start()
t1.join()



#3
import threading
lock=threading.RLock()
def f():
    with lock:
        print("thread started")
        f1()
def f1():
    with lock:
        print("nested function running")
t1=threading.Thread(target=f)
t2=threading.Thread(target=f)
t1.start()
t2.start()
t1.join()
t2.join()