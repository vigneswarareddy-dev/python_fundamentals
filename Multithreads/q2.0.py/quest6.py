#1
l1=[12,12,3,3,5,6,5,7,8,98,665,67]
l2=[]
for i in l1:
    if l1.count(i)==1:
        l2.append(i)
print(l2)





#2
l3=[1,2,3,4,8,67]
l4=[12,4,3,5,87]
l5=[]
for i in l3:
    if i not in l5:
        l5.append(i)
for j in l4:
    if j not in l5:
        l5.append(j)
print(l5)





#3
l6=[1,2,3,4,3,2]
l7=[1,2,4,3,2,4]
l6.sort()
l7.sort()
if len(l6)==len(l7):
    c=0
    for i in range(0,len(l6)):
        if l6[i]==l7[i]:
            c+=1
    if c==len(l6):
        print("True")
    else:
        print("False")
else:
    print("False")