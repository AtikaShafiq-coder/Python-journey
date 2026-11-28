
""" Here we practicing about variables in  python"""
#  This is a docstring 
print(__doc__)


print("hello world")
print("----Variables---")


# Python Variable Naming Rules:
# 1- We cannot use numbers at variable Start 
# 2- We cannot use spaces in variables
# 3- We shouldnot use special characters in variables except underscore (_)(e.g @,$,!etc)
# 4- Variable names are case-sensitive(In Python, uppercase and lowercase letters are treated as different characters. Therefore, variable names with different letter cases are considered different variables.)
# 5- Python keywords like if, for, and class cannot be used as variable names.

# We can write variables in python in three ways:

print("--pascalcase--")
# pascalcase = Every word starts with a capital letter
StudentName = "Atika"
TotalMarks = 90
MyAge = 21
print("name", StudentName,"age", MyAge, "marks",TotalMarks)

print("---Snake Case---")
# Words are separated by underscores (_)
student_name = "Atika"
total_marks = 90
my_age = 21
print("name",student_name ,"age",my_age , "marks",total_marks)

print("--Camel Case--")
# The first word starts with a small letter, and every next word starts with a capital letter
studentName = "Atika"
totalMarks = 90
myAge = 21
print("name",studentName ,"age",myAge, "marks",totalMarks)
