# 8) Armá un diccionario donde las claves sean nombres de
# productos y los valores su stock.
# Permití al usuario:
# • Consultar el stock de un producto ingresado.
# • Agregar unidades al stock si el producto ya existe.
# • Agregar un nuevo producto si no existe.

# Diccionario inicial de productos y stock
productos = {"manzana": 10,"banana": 5,"naranja": 8}

def consultar_stock(producto):
    if producto in productos:
        print(f"El stock de {producto} es: {productos[producto]}")
    else:
        print(f"El producto {producto} no existe en el inventario.")

def agregar_unidades(producto, unidades):
    if producto in productos:
        productos[producto] += unidades
        print(f"Se agregaron {unidades} unidades a {producto}. Nuevo stock: {productos[producto]}")
    else:
        print(f"El producto {producto} no existe. Use la opción para agregar un nuevo producto.")

def agregar_nuevo_producto(producto, stock_inicial):
    if producto not in productos:
        productos[producto] = stock_inicial
        print(f"Nuevo producto {producto} agregado con stock inicial: {stock_inicial}")
    else:
        print(f"El producto {producto} ya existe. Use la opción para agregar unidades.")

# Menú interactivo
while True:
    print("\nOpciones:")
    print("1. Consultar stock de un producto")
    print("2. Agregar unidades a un producto existente")
    print("3. Agregar un nuevo producto")
    print("4. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        producto = input("Ingrese el nombre del producto: ")
        consultar_stock(producto)
    elif opcion == "2":
        producto = input("Ingrese el nombre del producto: ")
        unidades = int(input("Ingrese las unidades a agregar: "))
        agregar_unidades(producto, unidades)
    elif opcion == "3":
        producto = input("Ingrese el nombre del producto: ")
        stock_inicial = int(input("Ingrese el stock inicial: "))
        agregar_nuevo_producto(producto, stock_inicial)
    elif opcion == "4":
        break
    else:
        print("Opción no válida. Intente de nuevo.")
