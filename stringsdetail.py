print("String Concatenation")
# Concatenation means joining two or more strings using the + operator.
first_name = "Atika"
last_name = "Shafiq"

full_name = first_name + " " + last_name

print(full_name)

print("--String Repetition--")
# We can repeat a string using the * operator.
name = "Python "

print(name * 3)
print("------------------")

print("--String Indexing--")
# Indexing means accessing a single character from a string using its position (index number).
# In Python, indexing starts from 0, not 1.
print("--Positive Indexing--")
# Index numbers start from 0 (left to right).
name = "ATIKA"

print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])

print("--Negative Indexing--")
# Negative indexing starts from -1 (right to left).
name = "ATIKA"

print(name[-1])
print(name[-2])
print(name[-3])

a="A"
print(ord(a)) #here we find unicode of A with the help of ord()
# if we move back 
b = 65
print(chr(b)) # unicode to character
print("-----------------")

print("--String Slicing--")
# Slicing means extracting a part of a string.
# start = Starting index
# end = Ending index (not included)
# string[start:end]
name = "ATIKA"

print(name[0:3])
print(name[1:4])
print(name[0:5])
print("--Slicing with Step--")
# string[start:end:step]
name = "PYTHON"

print(name[0:6:2])
print(name[::2])
print(name[::-1]) # reverse string


