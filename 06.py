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
