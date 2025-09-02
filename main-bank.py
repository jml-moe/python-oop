from bank import BankAccount

jamil_account = BankAccount("Jamil", 1000)
miell_account = BankAccount("Miell", 700)

jamil_account.check_balance()
miell_account.check_balance()

jamil_account.deposit(500)
miell_account.withdraw(350)

jamil_account.check_balance()
miell_account.check_balance()