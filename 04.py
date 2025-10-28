#4) Escribí un programa que permita almacenar y consultar números telefónicos.
#• Permití al usuario cargar 5 contactos con su nombre como clave y 
# número como valor.
#• Luego, pedí un nombre y mostrale el número asociado, si existe.
guia_telefonica={}
for i in range(0,2,1):
    nombre=str(input("Introduzca un nombre: ")).lower
    telefono=int(input("Introduzca un numero de telefono:"))
    guia_telefonica.update({nombre: telefono})
print(guia_telefonica)
pregunta=str(input("Introduzca el nombre de la perzona que desee saber su telefono: ")).lower
guia_telefonica.index(pregunta)