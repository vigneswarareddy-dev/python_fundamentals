class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def show_details(self):
        print("Employee name:",self.name)
        print("salary:",self.salary)
        