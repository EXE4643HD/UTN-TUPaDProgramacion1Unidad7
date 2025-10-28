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
