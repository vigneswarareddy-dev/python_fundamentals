#1
import threading
def sum(a,b):
    print("sum:",a+b)
t1=threading.Thread(target=sum,args=(18,122,))
t1.start()
print("completed")


#2
import threading
def hello(name):
    print("hello",name)
def age(x):
    print("your age is:",x)
t1=threading.Thread(target=hello,args=("vignesh",))
t2=threading.Thread(target=age,args=(18,))
t1.start()
t2.start()


#3
import threading
def show(message):
    print("msg:",message)
t1=threading.Thread(target=show,args=("learning python",))
t1.start()


#4
import threading
def multiply(a,b):
    print("product:",a*b)
t1=threading.Thread(target=multiply,args=(18,122,))
t1.start()
print("completed")


#5
import threading
def student(name):
    print("student name is:",name)
t1=threading.Thread(target=student,args=("john",))
t2=threading.Thread(target=student,args=("sam",))
t3=threading.Thread(target=student,args=("alex",))
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()