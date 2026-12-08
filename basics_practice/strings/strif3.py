#11
str=input("enter str:")
if str.startswith("PY") and str.endswith("ON"):
    print("yes")
else:
    print("no")


#12
age=input("enter age:")
age_=int(age)
if age_<13:
    print("child")
if age_>=13 and age_<=19:
    print("teenager")
if age_>=20 and age_<=59 :
    print("adult")
if age_>=60:
    print("senior")


#13
username="viggu"
password=123456
username1=input("enter username:")
password1=int(input("enter password:"))
if username1==username and password1==password:
    print("successful login")
elif username1!=username and password1==password:
    print("username incorrect")
elif username1==username and password1!=password:
    print("password incorrect")



#14
word=input("enter word:")
if len(word)>=3:
    if word[0] in "aeiouAEIOU" :
        print("vowel")
    else:
        print("consonant")



#15
product=input("enter product name:")
price=int(input("enter price:"))
product_="laptop"
product_1="phone"
if product==product_:
    print("price:",price-price/10)
elif product==product_1:
    print("price:",price-price/5)
else:
    print("no discount and final price:",price)