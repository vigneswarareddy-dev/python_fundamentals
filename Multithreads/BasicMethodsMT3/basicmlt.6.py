#1
import threading
def details(name,age,number):
    print("Name:",name)
    print("age:",age)
    print("number:",number)
t1=threading.Thread(target=details,kwargs={"name":"vignesh","age":18,"number":92891910})
t1.start()


#2
import threading
def car(name,brand,color):
    print(name,brand,color)
t1=threading.Thread(target=car,args=("bmw",),kwargs={"brand":"hhd","color":"black"})
t1.start()


#3
import threading
def employee(name, salary):
    print("employees name:",name)
    print("salary:",salary)
t1=threading.Thread(target=employee,kwargs={"name":"rahul","salary":50000})
t1.start()


#4
import threading
def product(name,price,quality):
    print("product name:",name)
    print("price:",price)
    print("quality:",quality)
t1=threading.Thread(target=product,kwargs={"name":"pen","quality":"good","price":30})
t1.start()


#5
import threading
def person(name,age,city):
    print("name:",name)
    print("age:",age)
    print("city:",city)
t1=threading.Thread(target=person,args=("rahul",),kwargs={"age":19,"city":"kurnool"})
t1.start()



