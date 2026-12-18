# 1. try
# - Contains the code that might generate an error.
# - Python first executes the code inside try.
# 2. except
# - Handles the error if an error occurs in the try block.
# - Prevents the program from crashing due to a handled exception.
# 3. else
# - Executes only when no exception occurs in the try block.
# 4. finally
# - Always executes, whether an exception occurs or not.
# - Commonly used for cleanup tasks, such as closing files.

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

except ValueError:
    print("Please enter valid numbers!")

except ZeroDivisionError:
    print("You cannot divide by zero!")

else:
    print("Division successful!")
    print("Result:", result)

finally:
    print("Program execution completed!")

# # with exception variable

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2
    print(result)

except Exception as e:
    print("An error occurred:", e)

else:
    print("Calculation successful!")

finally:
    print("Program completed!")


# with raise keyword
age = int(input("Enter your age: "))

if age < 18:
    raise ValueError("You must be 18 or older!")

print("You are eligible.")

# try, except, raise
try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise ValueError("You must be 18 or older!")
    

    print("You are eligible.")

except ValueError as e:
    print("Error:", e)



#example
try:
    balance = 5000

    amount = int(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Amount must be greater than zero!")

    if amount > balance:
        raise ValueError("Insufficient balance!")

    balance -= amount

except ValueError as e:
    print("Transaction Failed:", e)

else:
    print("Transaction Successful!")
    print("Withdrawn Amount:", amount)
    print("Remaining Balance:", balance)

finally:
    print("Thank you for using our ATM!")