
productos = []

while True:
    nombre = input("Ingrese el nombre del producto (o escriba 'fin' para terminar): ")

    if nombre.lower() == "fin":
        break

    precio = float(input("Ingrese el precio del producto: "))

    producto = {
        "nombre": nombre,
        "precio": precio
    }

    productos.append(producto)

def total_productos(lista):
    return len(lista)

def precio_promedio(lista):
    suma = 0
    for producto in lista:
        suma += producto["precio"]
    return suma / len(lista) if lista else 0

def producto_mas_caro(lista):
    caro = max(lista, key=lambda x: x["precio"])
    return caro["nombre"], caro["precio"]

def producto_mas_barato(lista):
    barato = min(lista, key=lambda x: x["precio"])
    return barato["nombre"], barato["precio"]


print("\n--- REPORTE DE PRODUCTOS ---")
print("Total de productos:", total_productos(productos))
print("Precio promedio:", precio_promedio(productos))

nombre_caro, precio_caro = producto_mas_caro(productos)
print("Producto más caro:", nombre_caro, "-", precio_caro)

nombre_barato, precio_barato = producto_mas_barato(productos)
print("Producto más barato:", nombre_barato, "-", precio_barato)

print("\nProductos ordenados de mayor a menor precio:")
ordenados = sorted(productos, key=lambda x: x["precio"], reverse=True)

for p in ordenados:
    print(p["nombre"], "-", p["precio"])