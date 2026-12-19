#1
import threading
c=0
def hello():
    global c
    c+=100
    print("hello",c)
t1=threading.Thread(target=hello)
t2=threading.Thread(target=hello)
t1.start()
t2.start()
t1.join()
t2.join()
print("final hello:",c)


#2
import threading
name="python"
def x():
    print("hello",name)
def y():
    print("hi",name)
t1=threading.Thread(target=x)
t2=threading.Thread(target=y)
t1.start()
t2.start()
t1.join()
t2.join()
print("final name:",name)


#3
import threading
language = "Python"
def hi():
    print("i am learning",language)
t1=threading.Thread(target=hi)
t2=threading.Thread(target=hi)
t3=threading.Thread(target=hi)
t1.start()
t2.start()
t3.start()


#4
import threading
salary=20000
def incrmnt():
    global salary
    salary+=5000
    print(salary)
t1=threading.Thread(target=incrmnt)
t2=threading.Thread(target=incrmnt)
t1.start()
t2.start()
t1.join()
t2.join()
print("final",salary)


#5
import threading
numbers=[]
n=0
def list():
    global n
    n+=10
    numbers.append(n)
    print(numbers)
t1=threading.Thread(target=list)
t2=threading.Thread(target=list)
t3=threading.Thread(target=list)
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print("final list:",numbers)