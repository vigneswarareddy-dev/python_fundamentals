#1
import queue
q=queue.Queue()
q.put("apple")
q.put(1)
print(q.get())
print(q.get())


#2
import queue
q=queue.Queue()
q.put("apple")
q.put(1)
print(q.get())
print(q.get())
print(q.qsize())
q.get()
print(q.qsize())
print(q.empty())


#3
import queue
import threading
q=queue.Queue()
def add():
    for x in range(1,6):
        q.put(x)
        print(x)
def sub():
    for x in range(1,6):
        q.get()
        print(x)
t1=threading.Thread(target=add)
t2=threading.Thread(target=sub)
t1.start()
t2.start()
t1.join()
t2.join()       



#4
import queue
q=queue.Queue(maxsize=3)
q.put("apple")
q.put("banana")
q.put("hjsik")
for i in range(3):
    print(q.get())
