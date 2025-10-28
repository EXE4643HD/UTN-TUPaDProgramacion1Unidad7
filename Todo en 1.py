#1) Dado el diccionario precios_frutas
#precios_frutas = {'Banana': 1200, 'Ananá': 2500, 'Melón': 3000, 'Uva': 1450}
#Añadir las siguientes frutas con sus respectivos precios:
#● Naranja = 1200
#● Manzana = 1500
#● Pera = 2300
precios_frutas={"Banana": 1200, "Ananá": 2500, "Melón": 3000, "Uva": 1450}
precios_frutas.update({"Naranja": 1200, "Manzana": 1500, "Pera": 2300})
print(precios_frutas)
print()
print()
#2) Siguiendo con el diccionario precios_frutas que resulta luego de 
# ejecutar el código desarrollado en el punto anterior, actualizar los 
# precios de las siguientes frutas:
#● Banana = 1330
#● Manzana = 1700
#● Melón = 2800
print("Ejercio 1")
precios_frutas={"Banana": 1200, "Ananá": 2500, "Melón": 3000, "Uva": 1450}
precios_frutas.update({"Naranja": 1200, "Manzana": 1500, "Pera": 2300})
print(precios_frutas)
print("Ejercicio 2")
precios_frutas.update({"Banana": 1330, "Manzana": 1700, "Melón": 2800})
print(precios_frutas)
print()
print()
#3) Siguiendo con el diccionario precios_frutas que resulta luego de 
#ejecutar el código desarrollado en el punto anterior, crear una lista que
#contenga únicamente las frutas sin los precios.
print("Ejercio 1")
precios_frutas={"Banana": 1200, "Ananá": 2500, "Melón": 3000, "Uva": 1450}
precios_frutas.update({"Naranja": 1200, "Manzana": 1500, "Pera": 2300})
print(precios_frutas)
print("Ejercicio 2")
precios_frutas.update({"Banana": 1330, "Manzana": 1700, "Melón": 2800})
print(precios_frutas)
print("Ejercicio 3")
frutas=list(precios_frutas.keys())
print(frutas)
print()
print()
#4) Escribí un programa que permita almacenar y consultar números telefónicos.
#• Permití al usuario cargar 5 contactos con su nombre como clave y 
# número como valor.
#• Luego, pedí un nombre y mostrale el número asociado, si existe.
guia_telefonica={}
for i in range(0,5,1):
    nombre=str(input("Introduzca un nombre: "))
    telefono=int(input("Introduzca un numero de telefono:"))
    guia_telefonica.update({nombre: telefono})
print(guia_telefonica)
print()
print()
# 5) Solicita al usuario una frase e imprime:
# • Las palabras únicas (usando un set).
# • Un diccionario con la cantidad de veces 
# que aparece cada palabra.
frase=str(input("Introduzca una frase: ")).lower().split()
lista= frase
palabrasUnicas= set(frase)
#------------------------------------------
print(palabrasUnicas)
#------------------------------------------

contador={}

for palabra in lista:
    if palabra in contador:
        contador[palabra]+=1
    else:
        contador[palabra]=1
#------------------------------------------
print(contador)
#------------------------------------------
print()
print()
# 6) Permití ingresar los nombres de 3 alumnos,
# y para cada uno una tupla de 3 notas.
# Luego, mostrá el promedio de cada alumno.

# Crear un diccionario para almacenar los alumnos y sus notas
alumnos = {}

# Ingresar datos para 3 alumnos
for i in range(3):
    print("------------------------------------------------")
    nombre = input("Ingrese el nombre del alumno: ")
    print()
    nota1 = float(input("Ingrese la primera nota: "))
    nota2 = float(input("Ingrese la segunda nota: "))
    nota3 = float(input("Ingrese la tercera nota: "))
    notas = (nota1, nota2, nota3)
    alumnos[nombre] = notas
print("------------------------------------------------")
# Calcular y mostrar el promedio de cada alumno
for nombre, notas in alumnos.items():
    promedio = sum(notas) / len(notas)
    print()
    print(f"El promedio de {nombre} es {promedio}")
print()
print()
# 7) Dado dos sets de números, representando dos listas de
# estudiantes que aprobaron Parcial 1 y Parcial 2:
# • Mostrá los que aprobaron ambos parciales.
# • Mostrá los que aprobaron solo uno de los dos.
# • Mostrá la lista total de estudiantes que aprobaron al
# menos un parcial (sin repetir).

# Definir los sets de estudiantes que aprobaron cada parcial
parcial1 = {1, 2, 3, 4, 5}
parcial2 = {4, 5, 6, 7, 8}

# Estudiantes que aprobaron ambos parciales (intersección)
ambos = parcial1 & parcial2
print(f"Estudiantes que aprobaron ambos parciales: {ambos}")

# Estudiantes que aprobaron solo uno de los dos (diferencia simétrica)
solo_uno = parcial1 ^ parcial2
print(f"Estudiantes que aprobaron solo uno de los dos: {solo_uno}")

# Lista total de estudiantes que aprobaron al menos un parcial (unión)
al_menos_uno = parcial1 | parcial2
print(f"Estudiantes que aprobaron al menos un parcial: {al_menos_uno}")
print()
print()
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
print()
print()
# 9) Creá una agenda donde las claves sean tuplas
# de (día, hora) y los valores sean eventos.

# Diccionario para la agenda: claves (día, hora), valores evento
agenda = {}

def agregar_evento(dia, hora, evento):
    clave = (dia, hora)
    if clave in agenda:
        print(f"Ya hay un evento en {dia} a las {hora}: {agenda[clave]}")
    else:
        agenda[clave] = evento
        print(f"Evento '{evento}' agregado para {dia} a las {hora}.")

def ver_eventos():
    if not agenda:
        print("No hay eventos en la agenda.")
    else:
        print("Eventos en la agenda:")
        for (dia, hora), evento in agenda.items():
            print(f"- {dia} a las {hora}: {evento}")

def ver_eventos_dia(dia):
    eventos_dia = {hora: evento for (d, hora), evento in agenda.items() if d == dia}
    if not eventos_dia:
        print(f"No hay eventos para el día {dia}.")
    else:
        print(f"Eventos para {dia}:")
        for hora, evento in eventos_dia.items():
            print(f"- {hora}: {evento}")

# Menú interactivo
while True:
    print("\nOpciones:")
    print("1. Agregar evento")
    print("2. Ver todos los eventos")
    print("3. Ver eventos de un día")
    print("4. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        dia = input("Ingrese el día (ej: lunes): ")
        hora = input("Ingrese la hora (ej: 10:00): ")
        evento = input("Ingrese el evento: ")
        agregar_evento(dia, hora, evento)
    elif opcion == "2":
        ver_eventos()
    elif opcion == "3":
        dia = input("Ingrese el día: ")
        ver_eventos_dia(dia)
    elif opcion == "4":
        break
    else:
        print("Opción no válida. Intente de nuevo.")
print()
print()
# 10) Dado un diccionario que mapea nombres de países
# con sus capitales, construí un nuevo diccionario donde:
# • Las capitales sean las claves.
# • Los países sean los valores.

# Diccionario original: países -> capitales
paises_capitales = {
    "Argentina": "Buenos Aires",
    "Brasil": "Brasília",
    "Chile": "Santiago",
    "Colombia": "Bogotá",
    "México": "Ciudad de México"
}

# Construir el nuevo diccionario: capitales -> países
capitales_paises = {capital: pais for pais, capital in paises_capitales.items()}
print("---------------------------------------------------")
# Mostrar el resultado
print("Diccionario original (países -> capitales):")
for pais, capital in paises_capitales.items():
    print(f"{pais}: {capital}")
print("---------------------------------------------------")
print("\nNuevo diccionario (capitales -> países):")
for capital, pais in capitales_paises.items():
    print(f"{capital}: {pais}")
