class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited. New balance: {self.balance}")

    def withdraw(self,amoumt):
        if amoumt > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amoumt
            print(f"{amoumt} withdrawn. New balance: {self.balance}")

    def display_balance(self):
        print(f"Account Holder: {self.name}")
        print(f"balance {self.balance}")
acc=BankAccount("Nandani",100000)
acc.deposit(10000)
acc.withdraw(20000)
acc.display_balance()