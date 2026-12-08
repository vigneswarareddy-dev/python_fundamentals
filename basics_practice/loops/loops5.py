#1
n=234538
largest=4
second=3
while n>0:
    x=n%10
    if x>largest:
        second=largest
        largest=x
    elif x>second:
        second=x
    n=n//10
print(second)


#2
nu=12331441515
count=[0,0,0,0,0,0,0,0,0,0]
while nu>0:
    di=n%10
    count[di]+=1
    nu//=10
print(count[0])
print(count[1])
print(count[2])
print(count[3])
print(count[4])
print(count[5])
print(count[6])
print(count[7])
print(count[8])
print(count[9])




#3

