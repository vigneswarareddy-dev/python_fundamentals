
#11
nu = [45, 12, 78, 23, 9, 56]
nu.sort()
print(nu)
nu.sort(reverse=True)
print(nu)

#12
n= [10, 20, 10, 30, 10, 40, 20]
print(n.count(10))
print(n.count(20))

#13
y= [45, 12, 89, 34, 67, 5]
print(max(y))
print(min(y))

#14
v = [1, 2, 3]
k = [4, 5, 6]
print(v+k)
print(3 in v+k)
print(v*2)
print(k*4)

#15
tup=(1,"v",True,None,1.23)
print(tup)
print(len(tup))
print(type(tup))

#16
color = ("red", "green", "blue", "yellow", "black")  
print(color[0],color[2],color[4])

#17
s = (10, 20, 30, 40, 50, 60)
print(s[0:3])
print(s[4:6])
print(s[1:5])

#18
d= (10, 20, 10, 30, 10, 40, 20)
print(d.count(10))
print(d.index(30))

#19
fruits_list = ["apple", "banana", "mango"]
fruits_tuple = ("apple", "banana", "mango")
fruits_list[1]="orange"

print(fruits_list)
print(fruits_tuple)

#20
j = [78, 92, 65, 88, 73]
print(max(j))
print(min(j))
print(sum(j)/5)
j.sort()
print(j)
u=tuple(j)
print(u)
print(j)
print(u)