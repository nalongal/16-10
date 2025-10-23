class bank_account:
    def __init__(self, owner ,account_number):
        self.account_number = account_number 
        self.owner = owner
        self.balance = 0 #porque se inicia el saldo
    def deposit(self,amount):
        new_balance = self.balance + amount
        self.balance = new_balance
        print(f"Has metido {amount}, ahora tienes {self.balance}")
    def get_balance(self):
        return self.balance 
    def withdraw(self, amount_2):
        new_balance_2 = self.balance - amount_2
        self.balance = new_balance_2
        print(f"Has quitado {amount_2}, ahora tienes {self.balance}")
     

