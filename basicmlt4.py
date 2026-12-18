#1
import threading
import time
def task1():
    time.sleep(1)
    print(threading.current_thread().name)
    time.sleep(1)
    print(threading.current_thread())
    time.sleep(1)
    print("Python started")
    time.sleep(1)
def task2():
    time.sleep(1)
    print(threading.current_thread().name)
    time.sleep(1)
    print(threading.current_thread())
    time.sleep(1)
    print("Java started")
    time.sleep(1)
t1=threading.Thread(target=task1,name="PythonThread")
t2=threading.Thread(target=task2,name="javaThread")
t1.start()
t2.start()




#2
import time
import threading
time.sleep(5)
def task1():
    print("task1 started")
    time.sleep(3)
def task2():
    print("task2 started")
    time.sleep(3)
def task3():
    print("task3 started")
    time.sleep(3)
t1=threading.Thread(target=task1)
t2=threading.Thread(target=task2)
t3=threading.Thread(target=task3)
t1.start()
t2.start()
t3.start()
print(threading.active_count())
t1.join()
t2.join()
t3.join()
print(threading.active_count())


#3
import time
import threading
def task():
    time.sleep(5)
t1=threading.Thread(target=task)
print(t1.is_alive())
t1.start()
print(t1.is_alive())
t1.join()
print(t1.is_alive())



#4
import time
import threading
def hello():
    print("hello i am xyz")
    time.sleep(5)
    print("bye i am leaving")
t1=threading.Thread(target=hello)
t1.daemon=True
t1.start()
print("xyz tells bye")


#5
import time
import threading
def task():
    print("working")
t1=threading.Thread(target=task)
t1.daemon=True
t1.start()

#6
import time
import threading
def task():
    print("started")
    time.sleep(4)
    print("finished")
t1=threading.Thread(target=task)
t1.daemon=True
t1.start()
print("main finished")


#7
import time
import threading
def task1():
    time.sleep(3)
    print("daemon finished")
def task2():
    time.sleep(6)
    print("Normal finished")
t1=threading.Thread(target=task1)
t2=threading.Thread(target=task2)
t1.daemon=True
t2.daemon=False
t1.start()
t2.start()
print("main finished")

#done