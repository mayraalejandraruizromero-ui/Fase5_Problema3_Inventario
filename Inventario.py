
# Programa de control de inventario
# Problema 3 - Fase 5
# Fundamentos de Programacion

# Matriz con la informacion de los articulos
# [Codigo, Nombre, Stock actual, Stock minimo]

inventario = [
    ["A001", "Arroz", 10, 25],
    ["A002", "Aceite", 30, 20],
    ["A003", "Azucar", 8, 15],
    ["A004", "Cafe", 12, 20],
    ["A005", "Leche", 40, 30]
]


# Funcion para calcular la cantidad que se debe pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Funcion principal para mostrar los resultados
def mostrar_inventario():

    print("======================================")
    print("       CONTROL DE INVENTARIO")
    print("======================================")

    for articulo in inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_reabastecimiento(
            stock_actual, stock_minimo
        )

        print("\nCodigo:", codigo)
        print("Articulo:", nombre)
        print("Cantidad a solicitar:", cantidad)

    print("\n======================================")
    print("       FIN DEL INFORME")
    print("======================================")


# Ejecucion del programa
mostrar_inventario()
