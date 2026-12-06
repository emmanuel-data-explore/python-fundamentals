"""
10 - Object-Oriented Programming (OOP)
--------------------------------------
Class = Blueprint. Object = Real thing built from that blueprint.
Run: python 10_object_oriented_programming.py
"""

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"+ Deposited {amount}. Balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("! Insufficient balance.")
            return
        self.balance -= amount
        print(f"- Withdrew {amount}. Balance: {self.balance}")

    def __str__(self):
        return f"Account({self.owner}: Rs.{self.balance})"


class SavingsAccount(BankAccount):
    def add_interest(self, rate=5):
        interest = self.balance * (rate / 100)
        self.deposit(interest)


acc = SavingsAccount("Ananya", 1000)
print(acc)
acc.deposit(500)
acc.withdraw(200)
acc.add_interest(rate=10)
print("Final:", acc)
