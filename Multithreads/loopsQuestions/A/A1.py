#1
numbers = [12, 45, 7, 89, 45, 23, 89, 67]
x=[]
for i in numbers:
    if i not in x:
        x.append(i)
if len(x)==1:
    print(x[0])
else:
    lar=x[0]
    seclar=x[1]
    for i in x:
        if i>lar:
            seclar=lar
            lar=i
        elif i>seclar:
            seclar=i
    print(seclar)








#2
n=12233345
v=list(str(n))
j=[]
for i in v:
    if i not in j:
        j.append(i)
for i in j:
    if v.count(i)==1:
        print(f"{i} appears {v.count(i)} time")
    else:
        print(f"{i} appears {v.count(i)} times")