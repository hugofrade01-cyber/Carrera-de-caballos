CABALLOS = [
    {"nombre": "[Anotop At]", "multiplicador": 2.0, "avance": (0, 5), "perfil": "Favorito"},
    {"nombre": "[Perro sanchez]", "multiplicador": 2.5, "avance": (1, 4), "perfil": "Equilibrado"},
    {"nombre": "[Al Bascal]", "multiplicador": 3.5, "avance": (2, 3), "perfil": "Sorpresa"},
]
def obtener_caballos():
    return CABALLOS
def buscar_caballo(nombre):
    for caballo in CABALLOS:
        if caballo["nombre"].lower() == nombre.lower():
            return caballo
    return None
def mostrar_caballos(caballos):
    print("\n========= CABALLOS DISPONIBLES =========")
    for i in range(len(caballos)):
        caballo = caballos[i]
        linea = str(i + 1) + ". " + caballo["nombre"].ljust(16)
        linea = linea + "| " + caballo["perfil"].ljust(12)
        linea = linea + "| Premio x" + str(caballo["multiplicador"])
        print(linea)
    print("========================================")
def pedir_eleccion(caballos):
    while True:
        texto = input("Elige tu caballo (número o nombre): ").strip()
        if texto.isdecimal() and 1 <= int(texto) <= len(caballos):
            return caballos[int(texto) - 1]
        caballo = buscar_caballo(texto)
        if caballo is not None:
            return caballo
        print("Opción no válida. Escribe un número del 1 al " + str(len(caballos)) + " o el nombre.")
def pedir_apuesta(saldo):
    while True:
        texto = input("¿Cuánto quieres apostar? (1-" + str(saldo) + "€, o 'todo'): ").strip().lower()
        if texto == "todo":
            return saldo
        if not texto.isdecimal():
            print("Introduce un número entero positivo, sin letras ni decimales.")
        elif int(texto) < 1:
            print("La apuesta mínima es 1€.")
        elif int(texto) > saldo:
            print("No tienes suficiente saldo. Máximo: " + str(saldo) + "€.")
        else:
            return int(texto)
def calcular_premio(apuesta, multiplicador):
    return int(apuesta * multiplicador)
def confirmar_apuesta(caballo, apuesta):
    premio = calcular_premio(apuesta, caballo["multiplicador"])
    print("\nApuesta: " + str(apuesta) + "€ a " + caballo["nombre"] + ".")
    print("Si gana, cobrarás " + str(premio) + "€.")
    while True:
        respuesta = input("¿Confirmas la apuesta? (s/n): ").strip().lower()
        if respuesta == "s" or respuesta == "si" or respuesta == "sí":
            return True
        if respuesta == "n" or respuesta == "no":
            return False
        print("Responde 's' o 'n'.")
def realizar_apuesta(saldo):
    if saldo < 1:
        print("No tienes saldo suficiente para apostar.")
        return None, 0, 0
    caballos = obtener_caballos()
    confirmada = False
    while not confirmada:
        mostrar_caballos(caballos)
        print("Saldo disponible: " + str(saldo) + "€")
        caballo = pedir_eleccion(caballos)
        apuesta = pedir_apuesta(saldo)
        confirmada = confirmar_apuesta(caballo, apuesta)
        if not confirmada:
            print("Apuesta cancelada. Vuelve a elegir.")
    print("¡Apuesta registrada! Suerte con " + caballo["nombre"] + ".")
    return caballo["nombre"], apuesta, caballo["multiplicador"]
