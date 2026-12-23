#1
import time
def work(name):
    print(f"{name} started")
    time.sleep(3)
    print(f"{name} finished")
for i in ["work1","work2","work3"]:
    work(i)

#2
import time
import threading
def greet():
    print("hello everyone")
    time.sleep(2)
    print("how are u")
def bye():
    print("doing good")
    time.sleep(3)
    print("ok bye")
t1=threading.Thread(target=greet)
t2=threading.Thread(target=bye)
t1.start()
t2.start()


