#1
try:
    a=18
    b=0
    print(a/b)
except ZeroDivisionError:
    print("cant divide by zero")
except ValueError:
    print("only int")


#2
try:
    age=int(input("age:"))
    if age<0:
        raise ValueError("negative no.")
    elif age<18:
        raise ValueError("Not eligible")
    else:
        print("eligible")
finally:
    print("completed")



#3
n=[1,2,3]
def ni():
    try:
        i=int(input("index:"))
        print("num:",n[i])
    except ValueError:
        print("enter int")
    except IndexError:
        print("i out of range")
    finally:
        print("completed")
ni()


