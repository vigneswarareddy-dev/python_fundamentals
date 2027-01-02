#1
l= [1, -2, 3, -4, 5, -6]
l1=[]
l2=[]
for i in l:
    if i<0:
        l1.append(i)
    if i>0:
        l2.append(i)
l1.extend(l2)
print(l1)






#2
l3= [0, 3, 7, 2, 5, 8, 4, 6, 1]
l4=[]
for i in l3:
    if i+1 in l3:
        l4.append(i)
print(len(l4)+1)







#3
l5 = [1, [2, 3], [4, 5], 6]
l6=[]
for i in l5:
    if isinstance(i,list)==False:
        l6.append(i)
    if isinstance(i,list)==True:
        l6.extend(i)
print(l6)