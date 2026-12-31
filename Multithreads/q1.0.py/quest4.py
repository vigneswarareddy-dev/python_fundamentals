#1
l=[1,3,43,5,22,432]
l1=[]
l2=[]
c=0
n=int(input("chunk size:"))
for i in l:
    l1.append(i)
    c+=1
    if len(l1)==n and c==n:
        x=l1.copy()
        l2.append(x)
        c=0
        l1.clear()
else:
    l2.append(l1)
print(l2)











#2
l3=[12,32,44,74,71]
l4=[82,811,82,88,72]
l5=[]
a=0
b=0
for i in range(len(l3)):
    if l3[i] in l3:
        a+=1
        if a==1:
            l5.append(l3[i])
            b=0
    if l4[i] in l4:
        b+=1
        if b==1:
            l5.append(l4[i])
            a=0
print(l5)