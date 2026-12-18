# Function are defined using the def keyword in Python. 
# Its a block of reusable code that we create and whenever we 
# want to call it we can call it by its name.
#   Functions can take input parameters, perform operations,
#  and return output values.


# def hello():
#     print("Hello World")

# print(hello())

# parameters the thing we accept 
# arguements are the thing that we pass to the function
# def greet(name):
#     print("Hello",name)

# greet("atika")


# sum of two numbers using function
# def sum(name,age): 
#     # positional arguements
#     print(f"my {name} and my age is {age}")

# sum("atika", 20)


# keyword arguements
# def greet(name, age):
#     print(f"Hello {name}, you are {age} years old.")

# greet(name="atika", age=20)


# # default arguements
# def add(a, b=45): #b is default arguement
#     print(f"sum is {a+b}")

# add(a=5)  # Output: sum is 50

# The return statement sends a value back from a 
# function to the place where the function was called.
#  We can store that value in a variable.

st = input("Enter the string: ")
def palindrome(st):
    # st = input("Enter the string: ")
    rev =""
    for i in range(len(st)-1, -1, -1):
        rev += st[i]
    
    if st==rev:
        print("palindrome")
    else:
        print("not palindrome")

palindrome(st)


