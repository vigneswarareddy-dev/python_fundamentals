#1
import threading
a=1
def x():
    global a
    if a<=11:
        a+=15
        print(a)
t1=threading.Thread(target=x)
t2=threading.Thread(target=x)
t3=threading.Thread(target=x)
t1.start()
t2.start()
t3.start()


#2
import threading 
bal=0
def hi():
    global bal
    bal+=1000
    print(bal)
t1=threading.Thread(target=hi)
t2=threading.Thread(target=hi)
t3=threading.Thread(target=hi)
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print("final:",bal)


#3
import threading
count=0
def sum():
    global count
    for i in range(100):
        count+=1
        print(count)
t1=threading.Thread(target=sum)
t2=threading.Thread(target=sum)
t1.start()
t2.start()
t1.join()
t2.join()
print("final value:",count)


#4
import threading
balance = 2000
def bal():
    global balance
    balance-=250
    print(balance)
t1=threading.Thread(target=bal)
t2=threading.Thread(target=bal)
t3=threading.Thread(target=bal)
t4=threading.Thread(target=bal)
t1.start()
t2.start()
t3.start()
t4.start()
t1.join()
t2.join()
t3.join()
t4.join()
print("final balance:",balance)


#5
import threading
score=0
def x():
    global score
    for i in range(20):
        score+=5
        print(score)
t1=threading.Thread(target=x)
t2=threading.Thread(target=x)
t3=threading.Thread(target=x)
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print("final score:",score)