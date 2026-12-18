#16
n=int(input("enter number:"))
h=n
x=0
while n>0:
    y=n%10
    n=n//10
print("first digit:",y)
z=h%10
print("last digit:",z)


#17
nu=int(input("enter number:"))
e=0
while nu>0:
    r=nu%10
    if r%2==0:
        e=e+r
    nu=nu//10
print(e)


#18
num=int(input("enter number:"))
q=0
while num>0:
    g=num%10
    if g%2!=0:
        q=q+g
    num=num//10
print(q)


#19
numb=int(input("enter number:"))
new=0
p=1
while numb>0:
    k=numb%10
    if k!=0:
        new=new+p*k
        p*=10

    numb//=10

print(new)


#20
m=int(input("enter number:"))

while m>0:
    u=m%10
    if u==0:
        print("present")
        
    m//=10
    