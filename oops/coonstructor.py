
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student("Atika", 20)
s2 = Student("Fatiq", 15)

s1.display()
s2.display()

#CLASS with constructor

class Factory:
    name = "GM Cables" #class attribute
    def __init__(self, material, zips,pockets):
        self.material = material  #instance attribute
        self.zips = zips
        self.pockets = pockets

    def show(self):
        print(f"the factory details are {self.material},{self.zips},{self.pockets}")


reebook = Factory("leather",3,2)
campus = Factory("nylone",3,4)
reebook.show()
campus.show()



