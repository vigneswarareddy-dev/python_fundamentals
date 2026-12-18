#1
str=input("enter word:")
if str[0:20]==str[-1: :-1]:
    print("palindrome")
else:
    print("not palindrome")


#2
st=input("enter char:")
if st in "aeiouAEIOU":
    print("vowel")
elif st in "BbCcDdFfGgHhJjKkLlMmNnPPQqrRsStTVvwWXxYyZz":
    print("consonant")
else:
    print("special character")


#3
username=input("enter username:")
if len(username)>=5 and len(username)<=15:
    print("valid username")
else:
    print("invalid username")


#4
password=input("enter password:")
if len(password)>=8:
    print("strong password")
else:
    print("weak password")


#5
x=input("enter value1:")
y=input("enter value2:")
if x.upper()==y.upper() or x.lower()==y.lower():
    print("same values")
else:
    print("different values")