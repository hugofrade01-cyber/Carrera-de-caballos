import random
import time
from Apuestas import obtener_caballos
from interfaz import dibujar_pista
PROB_TURBO = 0.1
PROB_TROPIEZO = 0.1
EXTRA_TURBO = 2
def crear_distancias(caballos):
    distancias = {}
    for caballo in caballos:
        distancias[caballo["nombre"]] = 0
    return distancias
def obtener_bonus(mejora):
    if mejora is None:
        return 0
    return mejora["bonus"]
def evento_aleatorio(nombre):
    numero = random.random()
    if numero < PROB_TURBO:
        return "turbo", "¡" + nombre + " activa el TURBO! (+" + str(EXTRA_TURBO) + ")"
    if numero < PROB_TURBO + PROB_TROPIEZO:
        return "tropiezo", "¡" + nombre + " tropieza y no avanza!"
    return "normal", ""
def calcular_avance(caballo, evento, bonus):
    if evento == "tropiezo":
        return 0
    minimo = caballo["avance"][0]
    maximo = caballo["avance"][1]
    avance = random.randint(minimo, maximo) + bonus
    if evento == "turbo":
        avance = avance + EXTRA_TURBO
    return avance
def avanzar_turno(distancias, caballos, caballo_elegido, bonus):
    mensajes = []
    for caballo in caballos:
        nombre = caballo["nombre"]
        evento, mensaje = evento_aleatorio(nombre)
        extra = 0
        if nombre == caballo_elegido:
            extra = bonus
        distancias[nombre] = distancias[nombre] + calcular_avance(caballo, evento, extra)
        if mensaje != "":
            mensajes.append(mensaje)
    return mensajes
def hay_llegada(distancias, meta):
    for nombre in distancias:
        if distancias[nombre] >= meta:
            return True
    return False
def obtener_ganador(distancias):
    maximo = max(distancias.values())
    lideres = []
    for nombre in distancias:
        if distancias[nombre] == maximo:
            lideres.append(nombre)
    if len(lideres) > 1:
        return "Empate"
    return lideres[0]
def simular_carrera(caballo_elegido, mejora=None, meta=30, pausa=1):
    caballos = obtener_caballos()
    distancias = crear_distancias(caballos)
    bonus = obtener_bonus(mejora)
    turno = 0
    dibujar_pista(distancias, meta)
    if bonus > 0:
        print(caballo_elegido + " corre con " + mejora["nombre"] + " (+" + str(bonus) + " por turno)")
    time.sleep(pausa)
    while not hay_llegada(distancias, meta):
        turno = turno + 1
        mensajes = avanzar_turno(distancias, caballos, caballo_elegido, bonus)
        dibujar_pista(distancias, meta)
        print("Turno " + str(turno))
        for mensaje in mensajes:
            print(mensaje)
        time.sleep(pausa)
    return obtener_ganador(distancias)
