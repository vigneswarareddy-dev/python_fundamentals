from i1 import Plant
class Flower(Plant):
    def __init__(self,name,color,type):
        self.type=type
        super().__init__(name,color)
    def show1(self):
        print("type of flower:",self.type)
f1=Flower("rose flower","red","non-polline")
f1.show1()
f1.show()