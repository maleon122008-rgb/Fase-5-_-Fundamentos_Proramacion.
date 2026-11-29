
# PROBLEMA 3: CONTROL DE INVENTARIO
# Fase 5 - Fundamentos de Programacion
# Mailen Ahide Leon Cifuentes 
# Grupo:213022B_2204
# Fecha: 28/11/2026

# 1. Funcion para calcular la cantidad que se debe solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# 2. Matriz con la informacion de los articulos
inventario = [
    ["A001", "Cuadernos", 5, 10],
    ["A002", "Lapiceros", 20, 15],
    ["A003", "Carpetas", 3, 12],
    ["A004", "Borradores", 8, 10],
    ["A005", "Marcadores", 15, 15]
]


# 3. Mostrar los resultados del inventario
print("===================================")
print("       CONTROL DE INVENTARIO")
print("===================================")

# 4. Recorrer la matriz utilizando un ciclo for
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # 5. Calcular la cantidad que se debe solicitar
    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    # 6. Mostrar la informacion
    print("\nCodigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad)

    print("-----------------------------------")

print("Proceso de inventario finalizado.")
