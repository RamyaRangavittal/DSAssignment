class Bank_Account:
    def __init__(self,account_holder,balance,account_type):
        self.account_holder=account_holder
        self.balance=balance
        self.account_type=account_type

    def deposit(self,amount):
        self.balance+= amount
        print(f"Rs{amount} deposited successfully")

    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance-=amount
            print(f"Rs{amount} withdrawn successfully")
        else:
            print("Insuffient balance")

    def display_balance(self):
        print("Account Holder:", self.account_holder)
        print("Account type", self.account_type)
        print("Current balance:", self.balance)

    print("----------------------------------------")

    # main section
if __name__=="__main__":
        #create 2 bank accounts
 account1 =Bank_Account("Ramesh",50000,"savings")
 account2= Bank_Account("Suresh",10000,"Current")

        # perform deposit and withdrawl operation
print("\n Account1 operations---------")
account1.display_balance()
account1.deposit(5000)
account1.withdraw(3000)
account1.display_balance()

print("\n Account2 operations---------")
account2.display_balance()
account2.deposit(1000)
account2.withdraw(40000)
account2.display_balance()

        

       
