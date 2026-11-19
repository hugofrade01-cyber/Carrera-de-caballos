MEJORAS = [
    {"nombre": "[AVE en primera clase]", "precio": 15, "bonus": 0.25},
    {"nombre": "[Coche oficial]", "precio": 30, "bonus": 0.5},
    {"nombre": "[Falcon presidencial]", "precio": 50, "bonus": 1},
]
ANCHO = 52
def obtener_mejoras():
    return MEJORAS
def mostrar_tienda(saldo):
    print("\n" + "=" * ANCHO)
    print("TIENDA DE MEJORAS".center(ANCHO))
    print("=" * ANCHO)
    print("0. Ninguna (no comprar nada)")
    for i in range(len(MEJORAS)):
        mejora = MEJORAS[i]
        linea = str(i + 1) + ". " + mejora["nombre"].ljust(24)
        linea = linea + str(mejora["precio"]).rjust(3) + "€"
        linea = linea + " | +" + str(mejora["bonus"]) + " avance/turno"
        print(linea)
    print("-" * ANCHO)
    print("Saldo disponible: " + str(saldo) + "€")
def pedir_opcion():
    while True:
        texto = input("Elige una mejora (0-" + str(len(MEJORAS)) + "): ").strip()
        if texto.isdecimal() and 0 <= int(texto) <= len(MEJORAS):
            return int(texto)
        print("Opción no válida. Escribe un número del 0 al " + str(len(MEJORAS)) + ".")
def puede_pagar(saldo, precio):
    return saldo - precio >= 1
def confirmar_compra(mejora):
    while True:
        respuesta = input("¿Comprar " + mejora["nombre"] + " por " + str(mejora["precio"]) + "€? (s/n): ").strip().lower()
        if respuesta == "s" or respuesta == "si" or respuesta == "sí":
            return True
        if respuesta == "n" or respuesta == "no":
            return False
        print("Responde 's' o 'n'.")
def comprar_mejora(saldo, caballo_elegido="tu caballo"):
    while True:
        mostrar_tienda(saldo)
        opcion = pedir_opcion()
        if opcion == 0:
            print("No compras ninguna mejora.")
            return saldo, None
        mejora = MEJORAS[opcion - 1]
        if not puede_pagar(saldo, mejora["precio"]):
            print("No puedes pagar " + mejora["nombre"] + ". Necesitas quedarte con al menos 1€ para apostar.")
        elif confirmar_compra(mejora):
            saldo = saldo - mejora["precio"]
            print("Has comprado " + mejora["nombre"] + " para " + caballo_elegido + ".")
            print("Bonus: +" + str(mejora["bonus"]) + " por turno. Saldo restante: " + str(saldo) + "€")
            return saldo, mejora
        else:
            print("Compra cancelada.")
def obtener_bonus(mejora):
    if mejora is None:
        return 0
    return mejora["bonus"]
