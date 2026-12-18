#5
class Animal:
    @staticmethod
    def make_sound():
        print("animal makes sound")
class Dog(Animal):
    @staticmethod
    def make_sound():
        print("dog barks")
class Cat(Animal):
    @staticmethod
    def make_sound():
        print("cat meows")
class Cow(Animal):
    @staticmethod
    def make_sound():
        print("cow moows")
d1=Dog()
c1=Cat()
c2=Cow()
list=[d1,c1,c2]
for i in list:
    i.make_sound()



#6
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("person name:",self.name)
        print("person age:",self.age)
class Employee(Person):
    def __init__(self,empId,name,age):
        self.empId=empId
        super().__init__(name,age)
    def id(self):
        print("employee id:",self.empId)
class Manager(Employee):
    def __init__(self,dept,empId,name,age):
        self.dept=dept
        super().__init__(empId,name,age)
    def dep(self):
        print("employees department:",self.dept)
m1=Manager("cse",92882,"vignesh",18)
m1.dep()
m1.display()
m1.id()


#7
class Camera:
    @staticmethod
    def take_photo():
        print("camera takes photo")
    @staticmethod
    def obj():
        print("it is an object")
    
class Phone:
    @staticmethod
    def make_call():
        print("phone makes call")
    @staticmethod
    def obj():
        print("it is an object")
class SmartPhone(Camera,Phone):
    @staticmethod
    def browse_internet():
        print("browse internet on SmartPhone")
    @staticmethod
    def obj():
        print("it is an object too")
x=SmartPhone()
x.browse_internet()
x.make_call()
x.take_photo()
x.obj()




#8
class Book:
    def __init__(self,name,author,price):
        self.name=name
        self.author=author
        self.price=price

class Library:
    def __init__(self,lib_name):
        self.lib_name=lib_name
        self.collec_books=[]
    def add_book(self,x):
        self.collec_books.append(x)
    def display_books(self):
        for x  in self.collec_books:
            print("          ")
            print("book name:",x.name)
            print("author name:",x.author)
            print("price of book:",x.price)

l1=Library("linger")
b1=Book("viggu","vick",80)
b2=Book("aha","aka",991)
l1.add_book(b1)
l1.display_books()



#9
class Product:
    tax_rate=0.05
    def __init__(self,name,price):
        self.__name=name
        self.__price=price
    @classmethod
    def update_tax(cls):
        cls.tax_rate=0.12
    @staticmethod
    def valid(s):
        if s>0:
            print("price of product is valid")
        else:
            print("product price is invalid")
    def calc(self):
        x=(self.__price)+(self.__price*self.tax_rate)
        print("final amount:",x)
p1=Product("chips",50)
p1.calc()
p1.valid(50)
p1.update_tax()    
p1.calc()




#10
class Payment:
    def __init__(self,amount):
        self.__amount=amount
    @staticmethod
    def process_payment():
        print("payment is being processed")
    def get_amount(self):
        print("payment amount is:",self.__amount)
class CreditCardPayment(Payment):
    @staticmethod
    def process_payment():
        print("payment is being processed through creditcard")  
class UPIPayment(Payment):
    @staticmethod
    def process_payment():
        print("payment is being processed through UPI")
class CashPayment(Payment):
    @staticmethod
    def process_payment():
        print("payment is being processed through cash")
a1=CreditCardPayment(600)
a2=UPIPayment(499)
a3=CashPayment(333)
p1=Payment(6000)
p1.get_amount()
for i in [a1,a2,a3]:
    i.process_payment()
    