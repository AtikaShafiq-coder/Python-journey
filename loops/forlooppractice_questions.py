"""Practice questions on loops"""
print(__doc__)

# print hello world n times

n = int(input("Enter the number: "))
for i in range(n):
    print("hello world")

# print natural numbers upto n

n = int(input("Enter the number: "))
for i in range(1,n+1):
    print(i,end=" ")

# reverse for loop print n to 1

n = int(input("\nEnter the number: "))
for i in range(n, 0, -1):
    print(i,end=" ")

# Take a number as input and print its table

n = int(input("\nEnter the number: "))
for i in range(1,11):
    print(n,"*",i,"=",n*i)

# sum upto n terms

n = int(input("\nEnter the number: "))
sum = 0
for i in range(0,n+1):
    sum+=i
print("sum upto",n,"is",sum)

# Factorial of a number

n = int(input("\nEnter the number: "))
factorial = 1
for i in range(1, n+1):
    factorial *= i
print("Factorial of", n, "is", factorial)


# print the sum of all even and odd numbers seperately 
# in a range seperately

n = int(input("\nEnter the number: "))
even_num = 0
odd_num = 0
for i in range(1,n+1):
    if i%2==0:
        even_num+=i #print even numbers
    else:
        odd_num+=i # print odd numbers
print("Sum of even numbers:", even_num)
print("Sum of odd numbers:", odd_num)

# print all the factors of a number
n = int(input("\nEnter the number: "))
print("Factors of", n, "are:")
for i in range(1, n + 1):
    if n % i == 0:
        print(i, end=" ")


# take a number nad check it is a perfect number or not

n = int(input("\nEnter the number: "))
sum_of_factors = 0
for i in range(1, n):
    if n % i == 0:
        sum_of_factors += i
        print("Factors of ",n, "are:", i)
if sum_of_factors == n:
    print(n, "is a perfect number.")
else:
    print(n, "is not a perfect number.")


# check whether the number is prime or not

n = int(input("\nEnter the number: "))
for i in range(2,n):
    if n%i==0:
        print(n,"is not a prime number")
        break
else:
    print(n,"is a prime number")

# other way to check prime number

n = int(input("\nEnter the number: "))
count = 0
for i in range(1,n+1):
    if n%i==0:
        count+=1 #count the number of factors
        
if count==2: 
     print(n,"is a prime number")
else:
     print(n,"is not a prime number")

# reverse a string simply by slicing

x = "Atika Shafiq"
print(x[::-1])

# another way to reverse a string

x = input("Enter the string: ")
b = ""
for i in range(len(x)-1,-1,-1):
     b+=x[i]

print("Reverse of the string is:",b)
     
# check whether the string is palindrome or not

x = input("Enter the string: ")
if x==x[::-1]:
    print("palindrome")
else:
    print("not a palindrome")

# count the number of digits, special characters and alphabets in a string

x = input("Enter you want to count: ")
digits_count= 0
spchr_count = 0
char_count = 0
for i in x:
     if i.isalpha():
            char_count+=1
     elif i.isdigit():
            digits_count+=1
     else:
            spchr_count+=1
print(f"Number of digits:{digits_count},Number of alphabets:{char_count},Number of special characters:{spchr_count}")
                

