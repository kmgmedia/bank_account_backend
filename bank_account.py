class BalanceException(Exception):
    pass

class BankAccount:
    def __init__(self, initialAmount, accountHolder):
        self.balance = initialAmount
        self.holder = accountHolder
        print(f"\nAccount '{self.holder}' created.\nBalance: ${self.balance:.2f}")

    def getBalance(self):
        print(f"\nAccount '{self.holder}' Balance = ${self.balance:.2f}")
        return self.balance
    
    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"\nDeposit complete.")
        self.getBalance()

    def viableTransaction(self, amount):
        if self.balance >= amount:
            return
        else:
            raise BalanceException(f"\nTransaction declined. Insufficient funds in account '{self.holder}' ${self.balance:.2f}.")
    
    def withdraw(self, amount):
        try:
            self.viableTransaction(amount)
            self.balance = self.balance - amount
            print("\nWithdraw Complete.")
            self.getBalance()
        except BalanceException as error:
            print(f'\nWithdraw interrupted: {error}')

    def transfer(self, targetAccount, amount):
        try:
            print('\n**********\n\nBeginning Transfer... >>>--->>>>--->>>>--->')
            self.viableTransaction(amount)
            self.withdraw(amount)
            targetAccount.deposit(amount)
            print('\nTransfer Complete! [*** SUCCESS ***]\n\n**********')
        except BalanceException as error:
            print(f'\nTransfer interrupted. [!!! FAILED !!!] {error}')

class InterestRewardsAccount(BankAccount):
    def deposit(self, amount):
        self.balance = self.balance + (amount * 1.05)
        print("\nDeposit complete with interest rewards.")
        self.getBalance()

class SavingsAccount(InterestRewardsAccount):
    def __init__(self, initialAmount, accountHolder):
        super().__init__(initialAmount, accountHolder)
        self.fee = 10
    def withdraw(self, amount):
        try:
            self.viableTransaction(amount + self.fee)
            self.balance = self.balance - (amount + self.fee)
            print("\nWithdraw completed.")
            self.getBalance()
        except BalanceException as error:
            print(f'\nWithdraw interrupted: {error}')