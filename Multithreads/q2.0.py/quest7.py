#1
l=[1,2,3,4,5,6]
l1=[]
l2=[]
n=int(input("N:"))
for i in l:
    c=1
    l1.append(i)
    if n-i in l:
        l1.append(n-i)
        c+=1
        if c==2:
            l2.append(l1.copy())
    l1.clear()
print(l2)






#2
l3 = [2, 2, 1, 2, 3, 2, 2]
c=None
for i in l3:
    if l3.count(i)>len(l3)/2:
        c=i
        break
if c==None:
    print("No majority")
else:
    print(c)
    





#3
l4 = [1, 3, 5, 2, 2]
for i in range(len(l4)):
    if sum(l4[0:i])==sum(l4[i+1:len(l4)]):
        print(i)
        break
