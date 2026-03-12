



try:
   
    saldo = int(input("Ingrese el saldo inicial: "))

    monto = int(input("Ingrese el monto a retirar: "))

    if monto < 0:
        print("Error: No se permiten valores negativos")

    elif monto > saldo:
        print("Error: Fondos insuficientes")

    else:
        saldo_restante = saldo - monto
        print("Retiro exitoso.")
        print("Saldo restante:", saldo_restante)

except ValueError:
    print("Error: Debe ingresar un número válido")