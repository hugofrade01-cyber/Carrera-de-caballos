import random  # Para generar probabilidades y tiradas de avance aleatorio
import time    # Para hacer pausas entre turnos y dar ritmo visual a la carrera
from apuestas import obtener_caballos
from interfaz import dibujar_pista

# Constantes de probabilidad y bonificación de eventos
PROB_TURBO = 0.1     # 10% de probabilidad de activar turbo
PROB_TROPIEZO = 0.1  # 10% de probabilidad de tropezar
EXTRA_TURBO = 2      # Casillas extra que suma el turbo

# Crea el marcador inicial poniendo a todos los caballos en la casilla 0
def crear_distancias(caballos):
    distancias = {}
    for caballo in caballos:
        distancias[caballo["nombre"]] = 0
    return distancias

# Extrae el bonus numérico de la mejora comprada (o 0 si no compró ninguna)
def obtener_bonus(mejora):
    if mejora is None:
        return 0
    return mejora["bonus"]

# Decide al azar si el caballo tiene turbo (10%), tropiezo (10%) o turno normal (80%)
def evento_aleatorio(nombre):
    numero = random.random()  # Número decimal aleatorio entre 0.0 y 1.0
    if numero < PROB_TURBO:
        return "turbo", "¡" + nombre + " activa el TURBO! (+" + str(EXTRA_TURBO) + ")"
    if numero < PROB_TURBO + PROB_TROPIEZO:
        return "tropiezo", "¡" + nombre + " tropieza y no avanza!"
    return "normal", ""

# Calcula cuántas casillas avanza un caballo en este turno según evento, dado y mejora
def calcular_avance(caballo, evento, bonus):
    if evento == "tropiezo":  # Si tropieza, pierde el turno y avanza 0
        return 0
    minimo = caballo["avance"][0]
    maximo = caballo["avance"][1]
    avance = random.randint(minimo, maximo) + bonus  # Tirada base + mejora de tienda
    if evento == "turbo":
        avance = avance + EXTRA_TURBO  # Suma casillas extra si activó turbo
    return avance

# Ejecuta una ronda completa para los 3 caballos, actualiza distancias y recoge avisos
def avanzar_turno(distancias, caballos, caballo_elegido, bonus):
    mensajes = []
    for caballo in caballos:
        nombre = caballo["nombre"]
        evento, mensaje = evento_aleatorio(nombre)
        extra = 0
        if nombre == caballo_elegido:  # Aplica la mejora solo al caballo elegido por el jugador
            extra = bonus
        distancias[nombre] = distancias[nombre] + calcular_avance(caballo, evento, extra)
        if mensaje != "":  # Guarda el aviso solo si ocurrió turbo o tropiezo
            mensajes.append(mensaje)
    return mensajes

# Comprueba si al menos un caballo ha alcanzado o superado la meta
def hay_llegada(distancias, meta):
    for nombre in distancias:
        if distancias[nombre] >= meta:
            return True
    return False

# Determina el ganador final o devuelve "Empate" si varios comparten la distancia máxima
def obtener_ganador(distancias):
    maximo = max(distancias.values())
    lideres = []
    for nombre in distancias:
        if distancias[nombre] == maximo:
            lideres.append(nombre)
    if len(lideres) > 1:
        return "Empate"
    return lideres[0]

# Función principal: prepara la carrera, repite los turnos hasta la meta y devuelve el ganador
def simular_carrera(caballo_elegido, mejora=None, meta=30, pausa=1):
    caballos = obtener_caballos()
    distancias = crear_distancias(caballos)
    bonus = obtener_bonus(mejora)
    turno = 0
    dibujar_pista(distancias, meta)  # Dibuja la salida inicial
    if bonus > 0:
        print(caballo_elegido + " corre con " + mejora["nombre"] + " (+" + str(bonus) + " por turno)")
    time.sleep(pausa)
    while not hay_llegada(distancias, meta):  # Bucle principal de turnos hasta que alguien cruce la meta
        turno = turno + 1
        mensajes = avanzar_turno(distancias, caballos, caballo_elegido, bonus)
        dibujar_pista(distancias, meta)
        print("Turno " + str(turno))
        for mensaje in mensajes:
            print(mensaje)
        time.sleep(pausa)
    return obtener_ganador(distancias)