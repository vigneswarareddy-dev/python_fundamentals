#11
set1={1,2,3,4}
set2={2,4,5,7,8}
print(set1.union(set2))
print(set1.intersection(set2))
print(set1.difference(set2))



#12
numbers = [10, 20, 10, 30, 20, 40, 30]
x=set(numbers)
print(x)



#13
a={1,3,5,6}
b={2,4,6,8}
print(a.intersection(b))


#14
n1={"viggu","ram","sam","jam"}
n2={"viggy","sam","rama"}
print(n1.intersection(n2))


#15
x={1,2,3,4,5}
y={4,5,6,7,8}
print(x.difference(y))



#16
s={1,2,3,4,5,6,7,8,9,10}
s1=(2,4,6,8,10)
s.difference_update(s1)
print(s)


#17
words = ["python", "java", "python", "c", "java", "html"]
w=set(words)
print(w)


#18
list1=[1,2,3,4,5,6]
list2=[6,7,8,9,2]
q=set(list1)
e=set(list2)
print(q.intersection(e))
print(q.difference(e))
print(e.difference(q))
print(q.union(e))

#19
p={1,2,3,4}
k={1,3}
print(k.issubset(p))