class bank_account:
    def __init__(self, owner):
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
#programamois tras definir
amount = float(input(f"Introduzca la cantidad que desea suministrar:"))
amount_2 = float(input(f"Introduzca la cantidad que desea retirar:"))
#creamos el objeto de la cuenta
cuenta = bank_account("owner") 
#objeto en función de la cantidad ingresada o retirada
cuenta.deposit(amount)
cuenta.withdraw(amount_2)
cuenta.get_balance()
#resultado
print(f"El saldo después de ingresar la cantidad es de {cuenta.get_balance()} €")
def __str__ (cuenta):
    print(cuenta)






