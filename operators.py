print("--Arithmetic Operators--")
# Arithmetic operators are used to perform mathematical operations such as addition, 
# subtraction, multiplication, division, etc.
print("Arithmetic operators (+, - , *, /,// floor division,** exponentiation,% modulus)")
a = 10
b = 3
#  we perform operations using BODMAS rule.
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b) # division
print("Floor Division:", a // b) # floor division
print("Modulus:", a % b) # modulus
print("Exponentiation:", a ** b)
# / → Gives the division result.
# // → Gives the floor of the division result.
# % → Gives the remainder.
print("--------------------")
print("----Assignment Operators----")
# Assignment operators are used to assign a value to a variable
print("most basic assignment operator is =")
print("-------------------")
print("--Compound Assignment Operators--")
# Compound assignment operators combine an arithmetic operation with an assignment operator.
x = 10
x += 5
print("Addition:", x)

x -= 3
print("Subtraction:", x)

x *= 2
print("Multiplication:", x)

x /= 4
print("Division:", x)

x //= 2
print("Floor Division:", x)

x %= 2
print("Modulus:", x)

x **= 3
print("Exponentiation:", x)

print("----------------")
print("Comparison Operators")
# Comparison operators are used to compare two values. They return a Boolean result: True or False
print("==, !=, >,<,>=,<=  (These are comparison operators)")
a = 10
b = 5

print(a == b)  # False
print(a != b)  # True
print(a > b)   # True
print(a < b)   # False
print(a >= b)  # True
print(a <= b)  # False
print("--String comparison by ASCII values--")

a = "C"
b = "c"
print(ord("C"))
print(ord("c"))
print(a>b)
print("BCD" < "FGH")
print(ord("B"),ord("C"),ord("D"),ord("F"),ord("G"))
#  we cannot compare strings with integer we compare strings with strings

print("---------------------")
print("Logical Operators")
# Logical operators are used to combine two or more conditions and return a Boolean result (True or False).

# Python has three logical operators:
# 1. and
# 2. or
# 3. not
print("AND Operator (and)")
# The and operator returns True only when both conditions are True.
age = 20
has_cnic = True
print(age >= 18 and has_cnic == True)

print("OR Operator (or)")
# The or operator returns True if at least one condition is True.
marks = 45
print(marks >= 50 or marks == 45 or marks < 67)

print("NOT Operator (not)")
# The not operator reverses the result.
# - True becomes False.
# - False becomes True.
is_student = True
print(not is_student)

print("In pythonLogical operator Precedence matters")
# not — First
# and — second
# or — last
print(True or False and not True)
print((not False and True) or (not True and False))
print(not False and (10 < 5 or 20 > 15) and not (5 == 10))
