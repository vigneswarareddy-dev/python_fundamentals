#6
x=int(input("enter number:"))
y=0
while x>0:
    x//=10
    y+=1
print(y)


#7
n=int(input("enter number:"))
y=0
while n>0:
    digit=n%10
    y+=digit
    n//=10
print(y)


#8
num=123
rev=0
while num>0:
    digit=num%10
    rev=rev*10+digit
    num=num//10

print(rev)



#9
nu=123
p=nu
reve=0
while nu>0:
    digity=num%10
    reve=reve*10+digity
    nu=nu//10

if p==reve:
    print("palindrome")
else:
    print("not palinndrome")


#10
g=0
while True:
    z=int(input("enter number:"))
    if z==0:
        break
    k=z%10
    g=g+k
   
print(g)


    


