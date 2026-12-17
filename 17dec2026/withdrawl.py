class bank:
    def_init_(self,balance):
        self.balance=balance
    def deposite(self,amount):
        self balance=self+amount
        print("deposite:",amount)
        print("total balance:",self balance)
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance=self balance-amount
            print("withdrawn amount:",amount)
            print("remaining balance:",self balance)
        else:
            print("insufficient balance")        
