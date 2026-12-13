class Account:
  def __init__(self,balance,accno):
    self.balance=balance
    self.accno=accno
  def debit(self,amount):
    self.balance-=amount
    print("debitted amount:",amount,"remaining balance:",self.balance)
  def credit(self,amount):
    self.balance+=amount
    print("creditted amount:",amount,"remaining balance:",self.balance)
a1=Account(10000,12345)
a1.debit(5000)
a1.credit(4000)
