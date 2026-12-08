#6
email=input("enter adress:")
if "@" and "." in email :
    print("valid email adress")
else :
    print("invalid email adress")


#7
q=input("enter word:")
if q[0]==q[-1]:
    print("same")
else :
    print("different")


#8
word=input("enter word:")
if len(word)<5:
    print("short")
elif len(word)>=5 and len(word)<=8 :
    print("medium")
elif len(word)>8:
    print("long")


#9
wrd=input("enter wrd:")
sentence=input("enter sentence:")
if wrd in sentence :
    print("word is present in sentence")
else:
    print("not present in sentence")


#10
password=input("enter password:")
if any(ch.isdigit() for ch in password) or any(ch.isupper() for ch in password):
    print("acceptable")
else:
    print("not acceptable")

