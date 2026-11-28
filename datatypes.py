"""Here we learn about Dtatypes in python """
print(__doc__)

# Data Types – Numeric Data Types
# int (Integer)
# float (Floating Point)
# complex (Complex Number)

print("---Integer (int)--")
# Integer represents whole numbers without decimal points.

age = 21
marks = 90
temperature = -5

print(age)
print(type(age))
print("--------------")

print("-- Float (float)--")
# Float represents numbers that contain a decimal point.
# Examples: 10.5, 20.75, 3.14, -5.5
price = 99.99
height = 5.6
percentage = 85.5

print(price)
print(type(price))
print("---------------")

print("--Complex (complex)--")
# Complex numbers contain two parts:
# - Real part
# - Imaginary part
# In Python, we use j for the imaginary part.
# Examples: 2j, 3+5j, 4-2j
number = 3 + 5j

print(number)
print(type(number))
print("-----------------")

print("---Bool---")
# Boolean (bool) is a data type that represents only two values:
# - True
# - False
# Important: In Python, the first letter must be capital.
# Boolean Data Type

is_student = True
is_married = False
is_learning_python = True

print(is_student)
print(is_married)
print(is_learning_python)

print(type(is_student))
print("------------------")

print("---Strings(str)----")
# A String (str) is a data type used to store text, characters, words, and sentences.

# In Python, we write strings inside quotation marks.

# We can use:
# - Single quotes ' '
# - Double quotes " "
# - Triple quotes ''' ''' or """ ""

# 1. Single Quotes
name = 'Atika'
print(name)

# 2. Double Quotes
city = "Lahore"
print(city)

# 3. Triple Quotes
message = """Hello!
Welcome to Python.
We are learning Strings."""
print(message)
print(type(name),type(city),type(message))


