from employee import Employee
class Manager(Employee):
    def __init__(self,name,salary,department):
        self.department=department
        Employee.__init__(self,name,salary)
    def show_department(self):
        print("Department:",self.department)
        Employee.show_details(self)
m1=Manager("Arjun",60000,"AI Engineering")
m1.show_details()
m1.show_department()
