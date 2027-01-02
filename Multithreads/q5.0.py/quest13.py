#1
arr = [1, 2, 4, 6, 8, 3, 10, 12]
c=0
m=0
for i in range(len(arr)):
    if arr[i]%2==0:
        c+=1
        if c>m:
            m=c
    else:
        c=0
print(m)







#2
a1 = [2, -4, 5, 3, -2, 6, -8, 4]
m=0
for i in range(len(a1)):
    x=a1[i]
    for j in range(i+1,len(a1)):
        x+=a1[j]
        if m<x:
            m=x
print(m)






