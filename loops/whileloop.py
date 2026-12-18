"""Practice questions on while loops
when to use a while loop?
- When the number of iterations is unknown.
- When a loop depends on a condition.
- When taking repeated input from the user.
- When a task needs to continue until a specific condition is met.

"""
print(__doc__)

# print the last digit of a number using while loop

# num = int(input("Enter the number: "))
# while num>0:
#     print(num%10) # print the last digit
#     num=num//10 # remove the last digit

# Reverse a number using while loop

# x = int(input("Enter the number: "))
# rev = 0
# while x>0:
#     rev=rev*10+x%10 # reverse the number
#     x=x//10
# print("Reverse of the number is:",rev)

# Check whether a number is palindrome or not using while loop
# x = int(input("Enter the number: "))
# copy = x
# rev = 0
# while x>0:
#     rev=rev*10+x%10 # reverse the number
#     x=x//10

# if copy==rev:
#     print("The number is a palindrome")
# else:
#     print("The number is not a palindrome")

# sum of first natural numbers
# x = 1
# total = 0

# while x <= 10:
#     total += x
#     x += 1

# # print("Sum of first 10 numbers:", total)


# # reverse the number using while loop 
# i=10
# while i>=1:
#     print(i)
#     i-=1

# i = 0
# while i<=10:
#     print(i)
#     i+=1


# i = 1
# count = 0
# while i<=50:
#     if i%3==0 and i%5==0:
#         count+=1
    
#     i+=1

# print("count", count)

#  calculate factorial using while loop



# Ask the user to enter a number and calculate the sum of its digits.
# num = int(input("Enter the number: "))
# total = 0
# while num >0:
#     digit = num%10
#     total+=digit
#     num = num//10

# print(total)


# Keep asking the user to enter a password until they enter the correct password.

correct_password = "123@_*56"

password = input("Enter the password: ")
while password != correct_password:
    print("password in incorrect")
    password=(input("Enter the password: "))

print("you accessed")


    
















