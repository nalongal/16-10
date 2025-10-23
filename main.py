from clases import bank_account #de clases cojo mis datos de la clase y los importo a este codigo
cuenta1 = bank_account( "nerea", 123)
amount = float(input(f"Introduzca la cantidad que desea suministrar:"))
amount_2 = float(input(f"Introduzca la cantidad que desea retirar:"))
print(cuenta1.get_balance())
print(cuenta1.deposit(amount))
print(cuenta1.withdraw(amount_2))

