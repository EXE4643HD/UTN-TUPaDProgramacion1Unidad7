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
