#OOP #1
class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
    def display_details(self):
        print("student name:",self.name)
        print("student rollnumber:",self.roll_no)
        print("student marks:",self.marks)
    def check_result(self):
        for i in self.marks:
            if i>=40:
                pass 
            else:
                print("fail..")
        if sum(self.marks)>=len(self.marks)*40:
            print("student passed")
        else:
            print("student failed")
s1=Student("vignesh",26718,[76,78,59])
s1.display_details()
s1.check_result()

s2=Student("ravi",38728,[12,46,49])
s2.check_result()



#2
class Employee:
    company_name="tecsox"
    def __init__(self,name,id,salary):
        self.name=name
        self.id=id
        self.salary=salary
    @classmethod
    def change_company(cls):
        cls.company_name="cognizent"
    @staticmethod
    def check_salary(person):
        if person.salary>0:
            print("valid salary")
        else:
            print("invalid salary")
    def display(self):
        print("employee name:",self.name)
        print("employee ID:",self.id)
        print("employee salary:",self.salary)
e1=Employee("vicky",83720,98888)
e1.display()
e1.check_salary(e1)
e2=Employee("ram",92828,0)
e2.check_salary(e2)



#3
class BankAccount:
    def __init__(self,acc_no,balance):
        self.__acc_no=acc_no
        self.__balance=balance
    def display_details(self):
        print("your account number:",self.__acc_no)
        print("your balance:",self.__balance)
    def check_balance(self):
        print("your remaining balance:",self.__balance)
    def deposit(self,amount):
        self.__balance+=amount
        print("deposited amount:",amount)
        print("the remaining balance:",self.__balance)
    def withdraw(self,amount):
        if self.__balance>=amount:
            self.__balance-=amount
            print("withdrawn amount:",amount)
            print("the remaining balance:",self.__balance)
        else:
            print("insufficient balance")
b1=BankAccount(91891019,10000)
b1.display_details()
b1.check_balance()
b1.deposit(2000)
b1.withdraw(500)
b2=BankAccount(92287281,0)
b2.deposit(899)
b2.withdraw(1888)




#4
class Vehicle:
    def __init__(self,brand,speed):
        self.brand=brand
        self.speed=speed
    def display_info(self):
        print("vehicle brand:",self.brand)
        print("vehicle speed in kmph:",self.speed)
class Car(Vehicle):
    def no_doors(self,brand,speed):
        print("number of doors is 5")
        super().__init__(brand,speed)
class Bike(Vehicle):
    def __init__(self,type):
        self.type=type
    def type_(self,brand,speed):
        print("bike type:",self.type)
        super().__init__(brand,speed)

c1=Car("toyota",150)
c1.no_doors("toyota",150)
c1.display_info()
b1=Bike("petrol")
b1.type_("zx10r",200)
b1.display_info()






