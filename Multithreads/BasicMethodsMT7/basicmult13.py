#1
import time
import threading
con=threading.Condition()
def x():
    with con:
        print("boy sleeping...")
        con.wait()
        print("boy studying.")
t=threading.Thread(target=x)
t.start()
time.sleep(3)
with con:
    print("mom coming>>")
    con.notify()
    time.sleep(1)
t.join()


#2
import time
import threading
c=threading.Condition()
def x():
    with c:
        print("worker sleeping..")
        c.wait()
        print("worker wakes up")
t=threading.Thread(target=x)
t.start()
time.sleep(2)
with c:
    print("main notifies")
    c.notify()
t.join()


#3
import time
import threading
c=threading.Condition()
def x():
    with c:
        print("workers sleeping..")
        c.wait()
        print("workers wake up")
t1=threading.Thread(target=x)
t2=threading.Thread(target=x)
t1.start()
t2.start()
time.sleep(2)
with c:
    print("main notifies")
    c.notify_all()
t1.join()
t2.join()



