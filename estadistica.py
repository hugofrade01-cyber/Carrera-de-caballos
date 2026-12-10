# Ancho (en caracteres) del resumen que se imprime en pantalla
ANCHO = 44


# Crea y devuelve un diccionario con todas las estadísticas a cero.
# saldo_inicial es el dinero con el que empieza el jugador (100 por defecto).
def crear_estadisticas(saldo_inicial=100):
    return {
        "jugadas": 0,              # carreras jugadas en total
        "ganadas": 0,              # carreras en las que acertó el caballo
        "perdidas": 0,             # carreras en las que falló
        "empates": 0,              # carreras que acabaron en empate
        "dinero_ganado": 0,        # beneficio total obtenido en apuestas ganadas
        "dinero_perdido": 0,       # dinero total perdido en apuestas falladas
        "mejor_premio": 0,         # el premio más alto cobrado
        "saldo_inicial": saldo_inicial,  # dinero con el que se empezó
        "apuestas_por_caballo": {},      # cuántas veces se apostó por cada caballo
    }


# Actualiza las estadísticas después de una carrera.
# Devuelve "empate", "ganada" o "perdida" según el resultado.
def registrar_partida(stats, caballo_elegido, ganador, apuesta, premio):
    # Suma una carrera jugada
    stats["jugadas"] = stats["jugadas"] + 1

    # Suma 1 al contador del caballo elegido (si no existía, empieza en 0)
    contador = stats["apuestas_por_caballo"]
    contador[caballo_elegido] = contador.get(caballo_elegido, 0) + 1

    # Caso 1: la carrera terminó en empate
    if ganador == "Empate":
        stats["empates"] = stats["empates"] + 1
        return "empate"

    # Caso 2: el caballo elegido ganó
    if ganador == caballo_elegido:
        stats["ganadas"] = stats["ganadas"] + 1
        # El beneficio real es el premio menos lo que se apostó
        stats["dinero_ganado"] = stats["dinero_ganado"] + premio - apuesta
        # Si este premio supera al mejor anterior, se guarda como récord
        if premio > stats["mejor_premio"]:
            stats["mejor_premio"] = premio
        return "ganada"

    # Caso 3: el caballo elegido perdió, se pierde lo apostado
    stats["perdidas"] = stats["perdidas"] + 1
    stats["dinero_perdido"] = stats["dinero_perdido"] + apuesta
    return "perdida"


# Calcula qué porcentaje es "parte" respecto a "total", con 1 decimal.
# Si total es 0 devuelve 0 para no dividir entre cero.
def calcular_porcentaje(parte, total):
    if total == 0:
        return 0
    return round(parte * 100 / total, 1)


# Busca el caballo por el que más veces se ha apostado.
# Si no hay apuestas, devuelve "Ninguno".
def caballo_favorito(stats):
    favorito = "Ninguno"
    maximo = 0
    # Recorre todos los caballos y se queda con el que tenga más apuestas
    for nombre in stats["apuestas_por_caballo"]:
        if stats["apuestas_por_caballo"][nombre] > maximo:
            maximo = stats["apuestas_por_caballo"][nombre]
            favorito = nombre
    return favorito


# Imprime una línea con la etiqueta a la izquierda y el valor a la derecha,
# para que todo quede alineado como una tabla.
def imprimir_linea(etiqueta, valor):
    # ljust(28) rellena la etiqueta con espacios hasta 28 caracteres
    # rjust(ANCHO - 28) alinea el valor a la derecha en el espacio que queda
    print(etiqueta.ljust(28) + str(valor).rjust(ANCHO - 28))


# Muestra en pantalla el resumen final de la sesión de juego.
def mostrar_resumen(stats, saldo_final):
    # Diferencia entre lo que tiene ahora y lo que tenía al empezar
    balance = saldo_final - stats["saldo_inicial"]

    # Cabecera del resumen
    print("\n" + "=" * ANCHO)
    print("RESUMEN DE LA SESIÓN".center(ANCHO))  # título centrado
    print("=" * ANCHO)

    # Estadísticas de carreras
    imprimir_linea("Carreras jugadas:", stats["jugadas"])
    imprimir_linea("Ganadas:", stats["ganadas"])
    imprimir_linea("Perdidas:", stats["perdidas"])
    imprimir_linea("Empates:", stats["empates"])
    imprimir_linea("Porcentaje de acierto:", str(calcular_porcentaje(stats["ganadas"], stats["jugadas"])) + "%")
    imprimir_linea("Caballo favorito:", caballo_favorito(stats))
    print("-" * ANCHO)  # línea separadora

    # Estadísticas de dinero
    imprimir_linea("Dinero ganado en apuestas:", "+" + str(stats["dinero_ganado"]) + "€")
    imprimir_linea("Dinero perdido en apuestas:", "-" + str(stats["dinero_perdido"]) + "€")
    imprimir_linea("Mejor premio cobrado:", str(stats["mejor_premio"]) + "€")
    imprimir_linea("Saldo inicial:", str(stats["saldo_inicial"]) + "€")
    imprimir_linea("Saldo final:", str(saldo_final) + "€")

    # El balance se muestra con "+" si es positivo o cero.
    # Si es negativo, el número ya lleva el "-".
    if balance >= 0:
        imprimir_linea("Balance total:", "+" + str(balance) + "€")
    else:
        imprimir_linea("Balance total:", str(balance) + "€")

    print("=" * ANCHO)  # línea final
