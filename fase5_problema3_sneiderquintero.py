def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_inventario(inventario):
    print("\nCodigo | Nombre | Stock actual | Stock minimo")
    print("------------------------------------------------")

    for articulo in inventario:
        print(articulo[0], "|", articulo[1], "|", articulo[2], "|", articulo[3])


def buscar_articulo(inventario, codigo):
    for articulo in inventario:
        if articulo[0].upper() == codigo.upper():
            return articulo
    return None


def registrar_venta(inventario):
    codigo = input("Ingrese el codigo del articulo vendido: ").strip()
    articulo = buscar_articulo(inventario, codigo)

    if articulo is None:
        print("No existe un articulo con ese codigo.")
        return

    try:
        cantidad = int(input("Ingrese la cantidad vendida: "))
    except ValueError:
        print("La cantidad debe ser un numero entero.")
        return

    if cantidad <= 0:
        print("La cantidad vendida debe ser mayor que cero.")
        return

    if cantidad > articulo[2]:
        print("Stock insuficiente. Solo existen", articulo[2], "unidades.")
        return

    articulo[2] -= cantidad
    print("Venta registrada:", articulo[1], "- Stock restante:", articulo[2])


def mostrar_reabastecimiento(inventario):
    print("\nArticulos que necesitan ser rebastecidos:")
    print("Nombre del articulo | Cantidad exacta")
    print("---------------------------------------")

    hay_reabastecimiento = False

    for articulo in inventario:
        pedido = cantidad_a_pedir(articulo[2], articulo[3])

        if pedido > 0:
            print(articulo[1], "|", pedido)
            hay_reabastecimiento = True

    if not hay_reabastecimiento:
        print("Ningun articulo necesita reabastecimiento.")


inventario = [
    ["A001", "Cuaderno", 12, 20],
    ["A002", "Lapiz", 35, 25],
    ["A003", "Borrador", 8, 15],
    ["A004", "Regla", 10, 10],
    ["A005", "Cartuchera", 5, 12],
    ["A006", "Marcador", 18, 30]
]

while True:
    print("\n=== SISTEMA DE INVENTARIO ===")
    print("1. Mostrar inventario")
    print("2. Registrar venta")
    print("3. Mostrar articulos para reabastecer")
    print("4. Salir")

    opcion = input("Seleccione una opcion: ").strip()

    if opcion == "1":
        mostrar_inventario(inventario)
    elif opcion == "2":
        registrar_venta(inventario)
    elif opcion == "3":
        mostrar_reabastecimiento(inventario)
    elif opcion == "4":
        print("Programa finalizado.")
        break
    else:
        print("Opcion no valida.")
