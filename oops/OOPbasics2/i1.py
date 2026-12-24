class Plant:
    def __init__(self,name,color):
        self.name=name
        self.color=color
    def show(self):
        print("name of plant:",self.name)
        print("color of plant:",self.color)
p1=Plant("rose plant","green")
p1.show()
