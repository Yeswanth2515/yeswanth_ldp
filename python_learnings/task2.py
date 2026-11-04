class BankAccount:
    def __init__(self, initial_balance=0):
        # Private attribute (name mangling)
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient funds.")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance
acc = BankAccount(1000)  
acc.deposit(500)          
acc.withdraw(300)         

print(acc.get_balance())  

print(acc.__balance)      
