#6
names = ["x", "y", "z"]
marks = [85, 72, 91]
print({names[0]:marks[0],names[1]:marks[1],names[2]:marks[2]})


#7
dict={"Rama":4000,"c":9000, "Johna":200000}
t=max(dict.values())
print(list(dict.keys())[list(dict.values()).index(t)])


#8
str="vigneshhh"
print({str[0]:str.count(str[0]),str[1]:str.count(str[1]),str[2]:str.count(str[2]),str[3]:str.count(str[3]),str[4]:str.count(str[4]),str[5]:str.count(str[5]),str[6]:str.count(str[6])})


#9
dict1={"1":2,"3":6,"9":67,"11":22,"14":15}
dict2={"1":0,"3":63,"96":670,"111":282,"143":15143}
print(dict1|dict2)

#10
di={"m":99,"p":89,"c":88,"e":88,"s":97}
print(sum(di.values()))
print(max(di.values()))
print(min(di.values()))
print((sum(di.values()))/5)