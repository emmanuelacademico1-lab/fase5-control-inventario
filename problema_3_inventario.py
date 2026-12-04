
# PROGRAMA: CONTROL DE INVENTARIO
# FASE 5 - FUNDAMENTOS DE PROGRAMACION
# PROBLEMA 3

# 1. Matriz con los datos del inventario
# Formato: [Codigo, Nombre, Stock actual, Stock minimo]

inventario = [
    ["A001", "Arroz", 10, 20],
    ["A002", "Aceite", 25, 15],
    ["A003", "Azucar", 5, 18],
    ["A004", "Leche", 12, 12],
    ["A005", "Harina", 8, 25],
    ["A006", "Cafe", 30, 20]
]


# 2. Funcion para calcular el reabastecimiento

def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_solicitar = stock_minimo - stock_actual
    else:
        cantidad_solicitar = 0

    return cantidad_solicitar


# 3. Inicializacion de variables para el resumen

total_articulos = 0
articulos_reabastecer = 0
total_unidades_solicitar = 0


# 4. Presentacion del informe

print("================================================")
print("          REPORTE DE CONTROL DE INVENTARIO")
print("================================================")


# 5. Recorrido de la matriz mediante un ciclo FOR

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamada a la funcion
    cantidad_solicitar = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    # Actualizacion del total de articulos
    total_articulos += 1

    # Acumulacion de unidades que deben solicitarse
    total_unidades_solicitar += cantidad_solicitar

    # Contabilizar articulos que necesitan reabastecimiento
    if cantidad_solicitar > 0:
        articulos_reabastecer += 1

    # Mostrar informacion del articulo
    print("------------------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad_solicitar)


# 6. Presentacion del resumen general

print("\n================================================")
print("              RESUMEN DEL INVENTARIO")
print("================================================")

print("Total de articulos evaluados:", total_articulos)
print("Articulos que necesitan reabastecimiento:",
      articulos_reabastecer)

print("Articulos sin necesidad de reabastecimiento:",
      total_articulos - articulos_reabastecer)

print("Total de unidades que deben solicitarse:",
      total_unidades_solicitar)

print("================================================")
print("       PROCESO DE INVENTARIO FINALIZADO")
print("================================================")
