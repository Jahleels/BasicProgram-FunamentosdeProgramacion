# =========================================
# FASE 5 - EVALUACIÓN FINAL POA
# FUNDAMENTOS DE PROGRAMACIÓN
# Problema 3 - Control de Inventario
# =========================================

# Matriz de inventario
inventario = [
    ["A101", "Teclado", 5, 10],
    ["A102", "Mouse", 15, 10],
    ["A103", "Monitor", 3, 8],
    ["A104", "USB", 20, 15],
    ["A105", "Laptop", 2, 5]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Título del reporte
print("===================================")
print("     REPORTE DE REABASTECIMIENTO")
print("===================================")

# Recorrer matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("\nCódigo:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)

print("\n===================================")
print("        FIN DEL REPORTE")
print("===================================")