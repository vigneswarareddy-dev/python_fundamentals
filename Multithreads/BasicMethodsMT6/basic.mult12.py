#1
import time
import threading
event=threading.Event()
def x():
    print("car started")
    event.wait()
    print("car started back")
t1=threading.Thread(target=x)
t1.start()
time.sleep(2)
print("car problem being rectified...")
event.set()


#2
import time
import threading
event=threading.Event()
def f():
    print("reading books")
    event.wait()
    print("completed reading")
    event.clear()
    print("again starting")
    time.sleep(2)
    event.wait()
    print("back to reading")
t1=threading.Thread(target=f)
t1.start()
time.sleep(3)
print("understanding...")
event.set()
time.sleep(3)
print("difficulties..")
event.set()
t1.join()


#3
import time
import threading
event=threading.Event()
def a():
    print("waiting for ppermission")
    event.wait()
    print("permission granted")
t1=threading.Thread(target=a)
t1.start()
time.sleep(3)
print("main thread gives")
event.set()
t1.join()


#4
import time
import threading
event=threading.Event()
ready=threading.Event()
def a():
    print("worker for first signal")
    event.wait()
    print("first signal received")
    event.clear()
    print("worker for second signal")
    ready.set()
    event.wait()
    print("second signal received")
t1=threading.Thread(target=a)
t1.start()
time.sleep(2)
print("main gives it")
event.set()
time.sleep(2)
ready.wait()
print("main gives second")
event.set()
t1.join()


#5
import time
import threading
event=threading.Event()
def start_event():
    print("work started")
def finish_event():
    print("work completing")
def tr():
    print("worker comes")
    event.wait()
    start_event()
    print("some work done")
    finish_event()
t1=threading.Thread(target=tr)
t1.start()
print("main gives work")
event.set()
t1.join()