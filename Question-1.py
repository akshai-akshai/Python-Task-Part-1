class BankAccount:
    balance = 0

    def deposite(self,amount):
        if amount > 0:
            self.balance  += amount
            print(amount ,' deposited')
        else:
            print(' Something went wrong in deposite amount')
    
    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount
            print(amount ,' Withdrowed')
        else:
            print('Insufficient balance')

    def check_balance(self):
        print('Current balance',self.balance)


class SavingsAcoount(BankAccount):
    interestrate = 0.4

    def add_interest(self):
        interest = self.balance * self.interestrate
        self.balance += interest
        print(f"Interest ₹{interest:.2f} added.")

class CurrentAccount(BankAccount):
    trance_fee = 20

    def withdrawes(self, amount):
        total = amount + self.trance_fee
        if total < self.balance:
            self.balance -= total
            print(amount,'is withdrawed with',self.trance_fee,'(transacion fees)')
        else:
            print('insufficient balace for withdraw')


s=SavingsAcoount()
s.deposite(1000)
s.add_interest()
s.check_balance()

c=CurrentAccount()
c.deposite(2000)
c.withdrawes(200)
c.check_balance()



# acc = BankAccount()
# acc.deposite(1000)
# acc.withdraw(300)
# acc.check_balance()