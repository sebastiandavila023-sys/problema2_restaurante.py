# Problema 2 - Promoción en el menú del restaurante

menu = [
    ["Hamburguesa", "Platos fuertes", 25000],
    ["Pizza", "Platos fuertes", 32000],
    ["Ensalada", "Entradas", 12000],
    ["Limonada", "Bebidas", 6000],
    ["Brownie", "Postres", 9000],
    ["Lasaña", "Platos fuertes", 18000],
]

CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL = 20000
DESCUENTO = 0.15


def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        return precio_base - (precio_base * DESCUENTO)
    return precio_base


print("===== MENÚ DEL RESTAURANTE =====")
for i in range(len(menu)):
    print(i + 1, "-", menu[i][0], "|", menu[i][1], "| $", menu[i][2])

print()
print("Promoción: 15 por ciento de descuento en", CATEGORIA_OBJETIVO,
      "con precio base mayor a $", UMBRAL)
print()

# Preguntar qué producto se va a comprar (con validación)
opcion = int(input("¿Qué producto desea comprar? (escriba el número): "))
while opcion < 1 or opcion > len(menu):
    opcion = int(input("Opción no válida. Escriba un número del 1 al "
                       + str(len(menu)) + ": "))

# Tomar el producto elegido
producto = menu[opcion - 1]
nombre = producto[0]
categoria = producto[1]
precio_base = producto[2]

precio_final = calcular_precio_final(categoria, precio_base)

# Mostrar el resultado
print()
print("Producto:", nombre)
print("Precio base: $", precio_base)

if precio_final < precio_base:
    print("¡Cumple las condiciones para el descuento!")
else:
    print("No cumple las condiciones para el descuento.")

print("Precio final: $", precio_final)