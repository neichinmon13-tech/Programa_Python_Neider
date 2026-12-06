# Problema 3

inventario = [
    ["A001", "Cable UTP Cat6(caja * 305mt)", 10, 30],
    ["A002", "Cámara Bala 4MP", 6, 10],
    ["A003", "Conector RJ45 CAT 6", 110, 100],
    ["A004", "Disco Duro 8TB", 3, 20],
    ["A005", "Fuente 12V 2A", 20, 20],
]

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

print("== ARTÍCULOS QUE NECESITAN REABASTECIMIENTO ==\n")

for articulo in inventario:
    codigo, nombre, stock_actual, stock_minimo = articulo

    cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    if cantidad_pedir > 0:
        print(f"- {nombre}: pedir {cantidad_pedir} unidades "
              f"(Stock actual: {stock_actual} / Mínimo: {stock_minimo})")

print("\n== LISTA COMPLETA ==")
for articulo in inventario:
    codigo, nombre, stock_actual, stock_minimo = articulo
    cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    print(f"{nombre}: Tienes {stock_actual} / Mínimo: {stock_minimo} / Pedir: {cantidad_pedir}")

input("\nPresiona ENTER para salir...")