print("--Type Conversion (Type Casting)--")
# Type conversion means changing one data type into another data type.
# Python provides built-in functions to convert data types.
# int(),float(),str(),bool(),complex()

print("--Types of Type Conversion--")
# There are two main types:
# 1. Implicit Type Conversion
# 2. Explicit Type Conversion
print("--Implicit Type Conversion--")
# Implicit means Python automatically converts one data type into another.
a = 10       # int
b = 5.5      # float

result = a + b

print(result)
print(type(result)) #Python automatically converts the integer 10 into a float before addition.

print("--. Explicit Type Conversion--")
print("String to Integer")
age = "21"

age = int(age)

print(age)
print(type(age))
print("--------------")

print("Integer to Float")
num = 10

num = float(num)

print(num)
print(type(num))

print("-----------")
print("--Integer to String--")
num = 100

num = str(num)

print(num)
print(type(num))

# Invalid Type Conversion: When we convert a str containing text (e.g., "Atika") into int using int("Atika")or float using float("Atika"), Python raises a ValueError.

print("--Boolean Conversion (bool())--")
# Boolean conversion means converting any data type into True or False using the bool() function.
print("Falsy Values (Return False)")

#  Falsy values 0,0.0,""(emptystring),[](emptylist),()(emptytuple),
# {}(empty dict),None(Nonetype),set()(empty set)
# these values return False
# Boolean Conversion

print(bool(0))
print(bool(1))
print(bool(0.0))
print(bool(""))
print(bool("Hello"))
print(bool([]))
print(bool([1, 2]))
print(bool(None))
