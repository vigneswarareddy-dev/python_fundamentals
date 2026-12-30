#1
for i in range(1,7):
    for j in range(1,i+1):
        print(j,end="")
    print()






#2
word= "python is easy and python is powerful"
w=word.split()
w1=[]
for i in w:
    if i not in w1:
        w1.append(i)
for i in w1:
    print(f"{i}: {w.count(i)}")
