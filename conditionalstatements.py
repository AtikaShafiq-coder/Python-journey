# print("---- Conditional Statements----")
# #  firstly if statement is check if if statemet is false then it moves to
# # elif statement and if elif statement is also false then it moves to 
# # else statement 

# print("Check which number is greater?")
# num1 = int(input("Enter the first number: "))
# num2 = int(input("Enter the second number: "))
# num3 = int(input("Enter the third number: "))
# if num1 > num2:
#     print("number 1 is greater")
# elif num2 > num3:
#     print("num2 is greater")
# else:
#     print("num3 is greater")


# print("Check the number is Even or Odd")
# num1 = int(input("Enter the first number: "))
# if num1%2==0:
#     print("Number is Even")
# else:
#     print("number is odd")


# print("Check for leap year")
# year = int(input("Enter the Year: "))
# if year%100==0 and year%400==0:
#     print("Year is a leapyear")
# elif year%100!=0 and year%4==0:
#     print("This is also a leap year")
# else:
#     print("not a leap year")

# print("Eligible for vote or not")
# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# if age>=18:
#     print(name, "you are eligible to vote")
# else:
#     print(" Sorry ",name, "you don't elegible to vote")



print("elif ladder ")
temp = float(input("Enter the temperature: "))
if temp<0:
    print("Freezing cold")
elif temp>=0 and temp<10:
    print("very cold")
elif temp>=10 and temp<20:
    print("cold")
elif temp>=20 and temp<30:
    print("Pleasent")
elif temp>=30 and temp<40:
    print("Hot")
else:
    print("very hot")


















