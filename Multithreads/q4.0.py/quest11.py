#1
l= [1, 2, -1, 0, -2, 1, 3]
t = 2
l1=[]
l2=[]
for i in range(len(l)):
    x=l[i+1:]
    y=l[:i]
    for j in x:
        for k in y:
            if l[i]+j+k==t:
                l1=sorted([l[i],j,k])
                
                if l1 not in l2:
                    l2.append(l1)
                    
print(l2)
        





#2
l3 = [2, 2, 1, 1, 2, 2, 2]
for i in l3:
    if l3.count(i)>len(l3)/2:
        print(i)
        break
else:
    print(-1)







#3
l4 = [3,4,8,1,2]
l5=[]
for i in range(1,101):
    l5.append(i)
for j in l4:
    if min(l5)  in l4:
        l5.remove(min(l5))
    else:
        print(min(l5))
        break