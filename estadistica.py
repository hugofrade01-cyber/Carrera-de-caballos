ANCHO = 44
def crear_estadisticas(saldo_inicial=100):
    return {
        "jugadas": 0,
        "ganadas": 0,
        "perdidas": 0,
        "empates": 0,
        "dinero_ganado": 0,
        "dinero_perdido": 0,
        "mejor_premio": 0,
        "saldo_inicial": saldo_inicial,
        "apuestas_por_caballo": {},
    }
def registrar_partida(stats, caballo_elegido, ganador, apuesta, premio):
    stats["jugadas"] = stats["jugadas"] + 1
    contador = stats["apuestas_por_caballo"]
    contador[caballo_elegido] = contador.get(caballo_elegido, 0) + 1
    if ganador == "Empate":
        stats["empates"] = stats["empates"] + 1
        return "empate"
    if ganador == caballo_elegido:
        stats["ganadas"] = stats["ganadas"] + 1
        stats["dinero_ganado"] = stats["dinero_ganado"] + premio - apuesta
        if premio > stats["mejor_premio"]:
            stats["mejor_premio"] = premio
        return "ganada"
    stats["perdidas"] = stats["perdidas"] + 1
    stats["dinero_perdido"] = stats["dinero_perdido"] + apuesta
    return "perdida"
def calcular_porcentaje(parte, total):
    if total == 0:
        return 0
    return round(parte * 100 / total, 1)
def caballo_favorito(stats):
    favorito = "Ninguno"
    maximo = 0
    for nombre in stats["apuestas_por_caballo"]:
        if stats["apuestas_por_caballo"][nombre] > maximo:
            maximo = stats["apuestas_por_caballo"][nombre]
            favorito = nombre
    return favorito
def imprimir_linea(etiqueta, valor):
    print(etiqueta.ljust(28) + str(valor).rjust(ANCHO - 28))
def mostrar_resumen(stats, saldo_final):
    balance = saldo_final - stats["saldo_inicial"]
    print("\n" + "=" * ANCHO)
    print("RESUMEN DE LA SESIÓN".center(ANCHO))
    print("=" * ANCHO)
    imprimir_linea("Carreras jugadas:", stats["jugadas"])
    imprimir_linea("Ganadas:", stats["ganadas"])
    imprimir_linea("Perdidas:", stats["perdidas"])
    imprimir_linea("Empates:", stats["empates"])
    imprimir_linea("Porcentaje de acierto:", str(calcular_porcentaje(stats["ganadas"], stats["jugadas"])) + "%")
    imprimir_linea("Caballo favorito:", caballo_favorito(stats))
    print("-" * ANCHO)
    imprimir_linea("Dinero ganado en apuestas:", "+" + str(stats["dinero_ganado"]) + "€")
    imprimir_linea("Dinero perdido en apuestas:", "-" + str(stats["dinero_perdido"]) + "€")
    imprimir_linea("Mejor premio cobrado:", str(stats["mejor_premio"]) + "€")
    imprimir_linea("Saldo inicial:", str(stats["saldo_inicial"]) + "€")
    imprimir_linea("Saldo final:", str(saldo_final) + "€")
    if balance >= 0:
        imprimir_linea("Balance total:", "+" + str(balance) + "€")
    else:
        imprimir_linea("Balance total:", str(balance) + "€")
    print("=" * ANCHO)
