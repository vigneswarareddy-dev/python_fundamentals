#1
l = [1, 2,3,4]
l2=[]
l1=l.copy()
for i in l:
    x=1
    l1.remove(i)
    for j in l1:
        x*=j
    l2.append(x)
    l1.append(i)
print(l2)






#2
l3=[1, 2, 9, 2, 4, 5, 6,7, 1]
c=0
m=0
d=0
for i in range(len(l3)-1):
    if l3[i]<l3[i+1]:
        c+=1        
        if c>m:
            m=c
            d=i+1        
    else:
        c=0
print(l3[d-m:d+1])    






#3
l4 = [9, 1, 4, 7, 3, 2, 6, 5]
l4.sort()
c=0
m=0
for i in range(len(l4)-1):
    if l4[i+1]-l4[i]==1:
        c+=1
        if m<c:
            m=c
    else:
        c=0
print(m+1)
        