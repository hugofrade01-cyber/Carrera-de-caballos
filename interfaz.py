import os
TITULO = "SIMULADOR DE CARRERA DE CABALLOS"
ANCHO = 56
LARGO_MAXIMO = 40
# Elimina el contenido anterior de la consola para que
# la carrera se actualice visualmente en cada turno.
def limpiar_pantalla():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")
def mostrar_cabecera(texto=TITULO):
    print("=" * ANCHO)
    print(texto.center(ANCHO))
    print("=" * ANCHO)
def preparar_pantalla(texto=TITULO):
    limpiar_pantalla()
    mostrar_cabecera(texto)
def calcular_largo(meta):
    if meta > LARGO_MAXIMO:
        return LARGO_MAXIMO
    return meta
# Convierte la distancia real recorrida por el caballo
# en una posición visible dentro de la pista.
def escalar(distancia, meta, largo):
    if distancia > meta:
        distancia = meta
    return int(distancia * largo / meta)
def dibujar_carril(nombre, distancia, meta, largo):
    avance = escalar(distancia, meta, largo)
    linea = nombre.ljust(16) + "|" + "-" * avance + ">" + " " * (largo - avance) + "| META"
    if distancia >= meta:
        linea = linea + "  <-- ¡LLEGA!"
    print(linea)
def obtener_lider(distancias):
    lider = ""
    maximo = -1
    for nombre in distancias:
        if distancias[nombre] > maximo:
            maximo = distancias[nombre]
            lider = nombre
    return lider
# Determina qué caballo va en primera posición
# durante la simulación.
def mostrar_evento(evento):
    if isinstance(evento, list):
        for mensaje in evento:
            print(">> " + mensaje)
    elif evento != "":
        print(">> " + evento)
def dibujar_pista(distancias, meta, evento=""):
    preparar_pantalla()
    largo = calcular_largo(meta)
    print(" " * 16 + "|SALIDA" + " " * (largo - 5) + "|")
    print(" " * 16 + "|" + "~" * (largo + 1) + "|")
    for nombre in distancias:
        dibujar_carril(nombre, distancias[nombre], meta, largo)
    print(" " * 16 + "|" + "~" * (largo + 1) + "|")
    print("Va en cabeza: " + obtener_lider(distancias))
    mostrar_evento(evento)
# Muestra el ganador de la carrera y si el jugador
# ha ganado o perdido su apuesta.
def mostrar_resultado(ganador, caballo_elegido, premio):
    print("\n" + "=" * ANCHO)
    if ganador == "Empate":
        print("¡EMPATE! Recuperas tu apuesta.".center(ANCHO))
    else:
        print(("GANADOR: " + ganador.upper()).center(ANCHO))
        if ganador == caballo_elegido:
            print(("¡Has acertado! Cobras " + str(premio) + "€").center(ANCHO))
        else:
            print(("Tu caballo " + caballo_elegido + " no ha ganado.").center(ANCHO))
    print("=" * ANCHO)
def esperar_tecla():
    input("\nPulsa ENTER para continuar...")
