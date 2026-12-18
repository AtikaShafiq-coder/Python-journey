
class Factory:

    company = "ABC Bags"

    def __init__(self, material, price):
        self.material = material
        self.price = price

    # Instance Method
    def show_details(self):
        print("Material:", self.material)
        print("Price:", self.price)

    # Class Method
    @classmethod
    def show_company(cls):
        print("Company:", cls.company)

    # Static Method
    @staticmethod
    def calculate_tax(price):
        return price * 0.10


# Creating object
bag = Factory("Leather", 2000)

# Calling instance method
bag.show_details()

# Calling class method
Factory.show_company()

# Calling static method
tax = Factory.calculate_tax(2000)
print("Tax:", tax)

# mini project 

class Bank:

    # Class Attributes
    bank_name = "National Bank"
    total_accounts = 0

    # Constructor
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

        Bank.total_accounts += 1

    # Instance Method 1
    def account_details(self):
        print("\nAccount Holder:", self.name)
        print("Balance:", self.balance)

    # Instance Method 2
    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)
        print("New Balance:", self.balance)

    # Instance Method 3
    def withdraw(self, amount):
        if amount <= self.balance and amount > 0:
            self.balance -= amount
            print("Withdrawn:", amount)
            print("Remaining Balance:", self.balance)
        else:
            print("Insufficient Balance or Invalid Amount!")

    # Class Method
    @classmethod
    def bank_details(cls):
        print("\nBank Name:", cls.bank_name)
        print("Total Accounts:", cls.total_accounts)

    # Static Method
    @staticmethod
    def is_valid_amount(amount):
        return amount > 0


# Creating Objects
account1 = Bank("Atika", 5000)
account2 = Bank("Ali", 10000)


# Calling Instance Methods
account1.account_details()
account1.deposit(2000)
account1.withdraw(1000)

account2.account_details()


# Calling Class Method
Bank.bank_details()


# Calling Static Method
amount = 3000

if Bank.is_valid_amount(amount):
    print("\nValid Transaction Amount")
else:
    print("\nInvalid Transaction Amount")
