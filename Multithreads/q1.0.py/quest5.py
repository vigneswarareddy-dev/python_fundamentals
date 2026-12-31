#1
l1=[8,26,66,1,4,3,2,2,4,2,9,2]
n=int(input("num:"))
l2=[]
for i in l1:
    if n==i:
        pass
    else:
        l2.append(i)
print(l2)







#2
l3=[1,-2,-21,22,-44,68]
l4=[]
for i in l3:
    if i<0:
        i=0
        l4.append(i)
    else:
        l4.append(i)
print(l4)






#3
l5=[12,19,22,71,228,22772]
l6=[]
n=int(input("num:"))
for i in range(len(l5)):
    x=l5[i]-n
    if x>=0:
        z=i
        break
l5.insert(z,n)
print(l5)
    
        
