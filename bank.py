class BankAccount:
    def __init__(self, username, balance = 0):
        self.username = username
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited")
    
    def withdraw(self, amount):
        self.balance -= amount
        print(f"{amount} withdrawed!")

    def check_balance(self):
        print(f"Account: {self.username}, Balance: {self.balance}")


# jamil_account = BankAccount("Jamil", 1000)
# miell_account = BankAccount("Miell", 700)

# jamil_account.check_balance()
# miell_account.check_balance()

# jamil_account.deposit(500)
# miell_account.withdraw(350)

# jamil_account.check_balance()
# miell_account.check_balance()