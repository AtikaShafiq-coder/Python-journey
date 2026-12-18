# single level inheritance
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, roll_no, department):
        super().__init__(name, age)
        self.roll_no = roll_no
        self.department = department

    def show_student(self):
        self.show_person()
        print("Roll Number:", self.roll_no)
        print("Department:", self.department)

    def study(self):
        print(self.name, "is studying.")


# Creating Object
s1 = Student("Atika", 21, 101, "Computer Science")

s1.show_student()
s1.study()