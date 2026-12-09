#1
dict={"vignesh":18 , "rahul":28 , "ram":19 ,"sam":24 , "jamal":39 }
print(dict["vignesh"])
print(dict.get("rahul"))
print(dict.get("ram"))
print(dict.get("sam"))
print(dict.get("jamal"))


#2
d={"viggu":92,"rat":67 , "cat":45 ,"sat":83 , "jam":69}
if d.get("rat") >75:
    print("rat")
if d.get("cat") >75    :
    print("cat")
if d.get("sat") >75:
    print("sat")
if d.get("jam") >75:
    print("jam")
if d.get("viggu") >75:
    print("viggu")


#3
student = {"name": "Ravi", "age": 20, "course": "Python"}
student["city"]="kurnool"
student["age"]=25
print(student)


#4
student = {"name": "Ravi", "age": 20, "course": "Python"}
if "jamal" in student:
    print("exists")
else:
    print("not exists")


#5
x={"laptop":40000 , "phone":20000 , "TV":67000 , "fridge":50000}
print(sum(  x.values())) 


