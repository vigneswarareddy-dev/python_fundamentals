#1
l = [1, 2, 3, -4, -1, -9, 9,12]
l1=[]
l2=[]
for i in l: 
    if i>0:
        l1.append(i)
    if i<0:
        l2.append(i)   
l3=[]
minm=min(len(l1),len(l2))
for j in range(minm):
    l3.append(l1[j])
    l3.append(l2[j])
l3.extend(l1[minm:])
l3.extend(l2[minm:])
print(l3)






#2
prices = [7, 1, 5, 3, 6, 4]
s=0
for i in range(len(prices)-1):
    if max(prices[i+1:len(prices)])-prices[i]>s:
        s=max(prices[i+1:len(prices)])-prices[i]
print(s)






#3
l4 = [2, 4, 1, 6, 8, 10, 3, 12]
m=0
c=0
d=0
for i in range(len(l4)):
    if l4[i]%2==0:
        c+=1
        if c>m:
            m=c 
            d=i  
    else:
        c=0   
print(l4[d-m:d+1])     


