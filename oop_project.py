from bank_account import *

Dave = BankAccount(2000, "Dave")
Eve = BankAccount(3500, "Eve")

Dave.getBalance()
Eve.getBalance()

Eve.deposit(6000)

Dave.withdraw(25000)

Eve.transfer(Dave, 40)

Tim = InterestRewardsAccount(1000, "Tim")

Tim.getBalance()
Tim.deposit(100)

Tim.transfer(Dave, 200)

Bola = SavingsAccount(5000, "Bola")
Bola.getBalance()

Bola.deposit(300)

Bola.transfer(Eve, 200)