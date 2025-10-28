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
