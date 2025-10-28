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