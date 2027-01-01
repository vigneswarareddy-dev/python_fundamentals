#1
l= [3, 5, 2, 8, 6]
m=l[0]
sl=l[1]
for i in l:
    if i>m:
        sl=m
        m=i
    elif i>sl:
        sl=i
print(sl*m)





#2
l1 = [16, 17, 4, 3, 5, 2]
l2=[]
i=0

for i in range(i,len(l1)):
    c=0
    for el in range(i+1,len(l1)):
        if l1[i]>=l1[el]:
            c+=1
    if c==len(l1[i+1:len(l1)]):
        l2.append(l1[i])
    else:
        pass
            
print(l2)





#3
l3 = [3, -1, 5, -7, 2, -4]
l4=[]
for i in l3:
    if i<0:
        l4.append(i)
for i in l3:
    if i>0:
        l4.append(i)
    
print(l4)
