# Lista con los caballos disponibles. Cada caballo es un diccionario con:
#   "nombre"        -> cómo se llama el caballo
#   "multiplicador" -> por cuánto se multiplica la apuesta si gana
#   "avance"        -> mínimo y máximo de casillas que avanza en cada turno
#   "perfil"        -> descripción del tipo de caballo
CABALLOS = [
    {"nombre": "[Anotop At]", "multiplicador": 2.0, "avance": (0, 5), "perfil": "Favorito"},
    {"nombre": "[Perro sanchez]", "multiplicador": 2.5, "avance": (1, 4), "perfil": "Equilibrado"},
    {"nombre": "[Al Bascal]", "multiplicador": 3.5, "avance": (2, 3), "perfil": "Sorpresa"},
]


# Devuelve la lista de caballos disponibles.
def obtener_caballos():
    return CABALLOS


# Busca un caballo por su nombre (sin importar mayúsculas o minúsculas).
# Devuelve el diccionario del caballo, o None si no lo encuentra.
def buscar_caballo(nombre):
    # Recorre los caballos uno a uno
    for caballo in CABALLOS:
        # Compara los nombres en minúsculas para que "AL BASCAL" y "al bascal" coincidan
        if caballo["nombre"].lower() == nombre.lower():
            return caballo
    # Si termina el bucle sin encontrarlo, no existe
    return None


# Muestra en pantalla el menú con todos los caballos, numerados y alineados.
def mostrar_caballos(caballos):
    print("\n========= CABALLOS DISPONIBLES =========")
    # i va de 0 hasta el número de caballos - 1
    for i in range(len(caballos)):
        caballo = caballos[i]
        # Se suma 1 a i para que el menú empiece en 1 y no en 0
        # ljust(16) rellena el nombre con espacios para que quede en columna
        linea = str(i + 1) + ". " + caballo["nombre"].ljust(16)
        linea = linea + "| " + caballo["perfil"].ljust(12)
        linea = linea + "| Premio x" + str(caballo["multiplicador"])
        print(linea)
    print("========================================")


# Pide al usuario que elija un caballo, por número o por nombre.
# Repite la pregunta hasta que la respuesta sea válida y devuelve el caballo elegido.
def pedir_eleccion(caballos):
    # Bucle infinito: solo se sale con un return
    while True:
        # strip() quita los espacios sobrantes al principio y al final
        texto = input("Elige tu caballo (número o nombre): ").strip()

        # Opción 1: ha escrito un número entre 1 y el número de caballos
        if texto.isdecimal() and 1 <= int(texto) <= len(caballos):
            # Se resta 1 porque las posiciones de la lista empiezan en 0
            return caballos[int(texto) - 1]

        # Opción 2: ha escrito el nombre de un caballo
        caballo = buscar_caballo(texto)
        if caballo is not None:
            return caballo

        # Ni número válido ni nombre válido: avisa y vuelve a preguntar
        print("Opción no válida. Escribe un número del 1 al " + str(len(caballos)) + " o el nombre.")


# Pide al usuario cuánto quiere apostar.
# Acepta un número entero entre 1 y el saldo, o la palabra "todo".
# Repite la pregunta hasta que la cantidad sea válida y la devuelve.
def pedir_apuesta(saldo):
    while True:
        # strip() quita espacios y lower() lo pasa a minúsculas ("TODO" -> "todo")
        texto = input("¿Cuánto quieres apostar? (1-" + str(saldo) + "€, o 'todo'): ").strip().lower()

        # Si escribe "todo", apuesta todo su saldo
        if texto == "todo":
            return saldo

        # Comprueba que sea un número entero (sin letras, sin decimales, sin signo)
        if not texto.isdecimal():
            print("Introduce un número entero positivo, sin letras ni decimales.")
        # La apuesta mínima es 1€
        elif int(texto) < 1:
            print("La apuesta mínima es 1€.")
        # No puede apostar más de lo que tiene
        elif int(texto) > saldo:
            print("No tienes suficiente saldo. Máximo: " + str(saldo) + "€.")
        # Si pasa todas las comprobaciones, la apuesta es válida
        else:
            return int(texto)


# Calcula el premio que se cobraría si el caballo gana.
# int() quita los decimales del resultado.
def calcular_premio(apuesta, multiplicador):
    return int(apuesta * multiplicador)


# Muestra un resumen de la apuesta y pregunta al usuario si la confirma.
# Devuelve True si confirma y False si la cancela.
def confirmar_apuesta(caballo, apuesta):
    # Calcula cuánto cobraría si gana
    premio = calcular_premio(apuesta, caballo["multiplicador"])
    print("\nApuesta: " + str(apuesta) + "€ a " + caballo["nombre"] + ".")
    print("Si gana, cobrarás " + str(premio) + "€.")

    # Pregunta hasta que responda sí o no
    while True:
        respuesta = input("¿Confirmas la apuesta? (s/n): ").strip().lower()
        # Acepta "s", "si" y "sí" como respuesta afirmativa
        if respuesta == "s" or respuesta == "si" or respuesta == "sí":
            return True
        # Acepta "n" y "no" como respuesta negativa
        if respuesta == "n" or respuesta == "no":
            return False
        print("Responde 's' o 'n'.")


# Gestiona el proceso completo de apostar:
# mostrar caballos, elegir caballo, elegir cantidad y confirmar.
# Devuelve tres valores: nombre del caballo, cantidad apostada y multiplicador.
def realizar_apuesta(saldo):
    # Si no le queda dinero, no puede apostar
    if saldo < 1:
        print("No tienes saldo suficiente para apostar.")
        return None, 0, 0

    caballos = obtener_caballos()

    # Al principio la apuesta todavía no está confirmada
    confirmada = False

    # Repite todo el proceso mientras la apuesta no esté confirmada
    while not confirmada:
        mostrar_caballos(caballos)
        print("Saldo disponible: " + str(saldo) + "€")
        caballo = pedir_eleccion(caballos)
        apuesta = pedir_apuesta(saldo)
        # Si confirma, confirmada pasa a True y el bucle termina
        confirmada = confirmar_apuesta(caballo, apuesta)
        if not confirmada:
            print("Apuesta cancelada. Vuelve a elegir.")

    print("¡Apuesta registrada! Suerte con " + caballo["nombre"] + ".")
    # Devuelve los tres datos que necesita el resto del juego
    return caballo["nombre"], apuesta, caballo["multiplicador"]
