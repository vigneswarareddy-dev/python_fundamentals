#1
n = [3, -4, 2, -3, -1, 7, -5]
m=1000
for i in range(len(n)):
    s=n[i]
    for j in range(i+1,len(n)):
        s+=n[j]
        if m>s:
            m=s
print(m)








#2
n1 = [1, 0, 1, 1, 1]
c=0
x=[]
m=0
for i in range(len(n1)):
        c=0
        x=[]
        for j in range(i,len(n1)):
            if n1[j]==1:
                c+=1
                
            elif n1[j]==0:
                x.append(n1[j])
                if len(x)==1:
                    c+=1
                else:
                    break   
            if c>m:
                m=c 
                
    
print(m)
                
            








 
            