#1
n=20
x=2
for i in range(2,n+1):
    c=0
    for j in range(1,x+1):
        if x%j==0:
            c+=1
    if c==2:
        print(x,end=", ")
    x+=1
print()







#2
numbers = [10, 20, 30, 40, 50]
q=[]
for i in range(-1,-len(numbers)-1,-1):
    q.append(numbers[i])
print(q)


