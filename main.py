from Apuestas import realizar_apuesta, calcular_premio
from carrera import simular_carrera
from estadistica import crear_estadisticas, registrar_partida, mostrar_resumen
from interfaz import preparar_pantalla, mostrar_resultado, esperar_tecla
from tienda import comprar_mejora


def jugar():
    preparar_pantalla()
    nombre_usuario = input("Introduce tu nombre: ").strip()
    if nombre_usuario == "":
        nombre_usuario = "Jugador"
    saldo = 100
    stats = crear_estadisticas(saldo)
    seguir = True
    while seguir and saldo >= 1:
        preparar_pantalla()
        print("Hola " + nombre_usuario + ", tu saldo actual es: " + str(saldo) + "€")
        saldo, mejora = comprar_mejora(saldo)
        caballo_elegido, apuesta, multiplicador = realizar_apuesta(saldo)
        saldo = saldo - apuesta
        ganador = simular_carrera(caballo_elegido, mejora)
        premio = calcular_premio(apuesta, multiplicador)
        resultado = registrar_partida(stats, caballo_elegido, ganador, apuesta, premio)
        if resultado == "ganada":
            saldo = saldo + premio
        elif resultado == "empate":
            saldo = saldo + apuesta
        mostrar_resultado(ganador, caballo_elegido, premio)
        print("Tu saldo actual es: " + str(saldo) + "€")
        if saldo < 1:
            print("Te has quedado sin saldo. Fin del juego.")
        else:
            respuesta = input("¿Quieres jugar otra carrera? (s/n): ").strip().lower()
            seguir = respuesta == "s" or respuesta == "si" or respuesta == "sí"
    mostrar_resumen(stats, saldo)
    esperar_tecla()


if __name__ == "__main__":
    jugar()
