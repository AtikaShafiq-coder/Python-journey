print("--f-string (Formatted String)--")
# An f-string is used to insert variables or expressions directly inside a string.
# We write f before the quotation marks and use {} to insert variables.
name = "Atika"
age = 21

print(f"My name is {name} and my age is {age}")
print(f"My age after 5 years will be {age + 5}")

print("User Input by using input function (input())")
# In Python, the input() function is used to take information or data from the user while the program is running.
name = input("Enter your name: ")

print("Your name is:", name)

age = input("Enter your age: ")

print(age)
print(type(age))

# If we want to take an integer from the user, we use int() with input().
age = int(input("Enter your age: "))

print(age)
print(type(age))

#  practice task
name = input("Enter your name: ")
course = input("Enter your course: ")
age = int(input("Enter your age: "))
id = int(input("Enter your rollnumber: "))
marks = float(input("Enter your marks: "))


print(f"Name:{name} my age is {age} course enrolled in {course} id is {id} marks is {marks}" )

print(type(name))
print(type(age))
print(type(marks))
