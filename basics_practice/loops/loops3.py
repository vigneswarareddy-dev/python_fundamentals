#11
n=int(input("enter number:"))
count1=0
count2=0
while n>0:
    digit=n%10
    if digit%2==0:
        count1+=1
    else:
        count2+=1
    n=n//10
print(count1, "and",count2)


#12
w=int(input("enter number:"))
dit1=int(input("enter digit:"))
count=0
while w>0:
    x=w%10
    if dit1==x:
        count+=1
    w=w//10
print(count)


#13
h=int(input("enter number"))
largest=0
while h>0:
    last=h%10
    if last>largest:
        largest=last
    h=h//10
print(largest)


#14
j=int(input("enter number:"))
smallest=10
while j>0:
    d=j%10
    if d<=smallest:
        smallest=d
    j=j//10
print(smallest)


#15
value=int(input("enter value:"))
f=1
while value>0:
    s=value%10
    f*=s
    value=value//10
print(f)