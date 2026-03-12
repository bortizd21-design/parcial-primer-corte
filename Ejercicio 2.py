

def calcular_impuesto(valor, impuesto=19):
    return valor + (valor * impuesto / 100)

total = 0

for i in range(3):
    precio = float(input("Ingrese el precio del producto: "))
    precio_final = calcular_impuesto(precio)
    print("Precio con impuesto:", precio_final)
    total = total + precio_final

print("Total a pagar con impuestos:", total)