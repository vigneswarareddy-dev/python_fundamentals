#1
import threading
def x():
    for i in range(1,6):
        print(i)
t1=threading.Thread(target=x)
t2=threading.Thread(target=x)
t1.start()
t2.start()
t1.join()
t2.join()


#2
import threading
def x(name):
    print("name:",threading.current_thread().name)
    print("id:",threading.current_thread())
for i in range(1,11):
    t=threading.Thread(target=x,args=(f"task{i}",))
    t.start()



#3
import threading
def x(name,age,color):
    print("name:",name)
    print("age:",age)
    print("color:",color)
t1=threading.Thread(target=x,args=("vignesh",18),kwargs={"color":"blue"})
t1.start()




#4
import threading
import time
def x():
    print("hello")
    time.sleep(2)
    print("bye")
t1=threading.Thread(target=x,daemon=False)
t1.start()
t1.join()
print("everyone..")



