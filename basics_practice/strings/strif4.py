#16
n=input("enter value:")
n1=int(n)
if n1==0:
    print("value equal to zero")
elif n1>0:
    print("positive")
elif n1<0:
    print("negative")



#17
student_name=input("enter name:")
marks=input("enter marks:")
mark=int(marks)
if mark>=90 and mark<=100:
    print(student_name,"got A grade")
elif mark>=75 and mark<=89:
    print(student_name,"got A grade")
elif mark>60 and mark<=74:
    print(student_name,"got A grade")
elif mark>=40 and mark<=51:
    print(student_name,"got A grade")
elif mark<40:
    print(student_name, "has failed")



#18
sentence=input("enter sentence:")
if "PYTHON"in sentence.upper() or "python"in sentence.lower() or "PROGRAMMING"in sentence.upper() or "programming"in sentence.lower():
    print("valid")
else:
    print("invalid")



#19
u=int(input("enter val1:"))
v=int(input("enter val2:"))
op=input("enter operator:")
if op=="+":
    print(u+v)
elif op=="-":
    print(u-v)
elif op=="*":
    print(u*v)
elif op=="/":
    if v==0:
        print("cannot divide by 0")
    else:
        print(u/v)
else:
    print("invalid operator")   



#20
username=input("enter username:")
password=int(input("enter password:"))
age=int(input("enter age:"))
if len(username)>=5 and len(password)>=8 and age>=18 :
    print("registration successful")
elif len(username)<5 and len(password)>=8 and age>=18:
    print("username invalid")
elif len(username)>=5 and len(password)<8 and age>=18:
    print("password invalid")
elif len(username)<5 and len(password)>=8 and age<18:
    print("age invalid")
else:
    print("registration unsuccessful")