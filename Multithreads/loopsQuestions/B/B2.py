#1

for i in range(1,1001):
    c=0
    for j in range(1,i):
        if i%j==0:
            c+=j
    if c==i:
        print(c)






#2
numbers = [1, 2, 3, 2, 4, 1, 5, 3]
n=[]
for i in numbers:
    if i not in n:
        n.append(i)
print(n)