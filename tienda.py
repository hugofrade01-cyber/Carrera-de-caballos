# Módulo para comprar mejoras para un caballo en una carrera
# Constante lista de mejoras que se pueden comprar
# Cada mejora tiene un precio y un bonus que se aplica al caballo
MEJORAS = [
    {"nombre": "[AVE en primera clase]", "precio": 15, "bonus": 0.25},
    {"nombre": "[Coche oficial]", "precio": 30, "bonus": 0.5},
    {"nombre": "[Falcon presidencial]", "precio": 50, "bonus": 1},
]

# Se usa para indicar el ancho de pantalla que se pinta
ANCHO = 52


# Muestra la ventana con la lista de mejoras para elegir
# Usa constante ANCHO para fines decorativos
def mostrar_tienda(saldo):
    print("\n" + "=" * ANCHO)
    print("TIENDA DE MEJORAS".center(ANCHO))
    print("=" * ANCHO)
    print("0. Ninguna (no comprar nada)")
# Usa la variable línea para construír el texto que muestra de cada mejora
# Y el bucle para sacar una línea por cada mejora
    for i in range(len(MEJORAS)):
        mejora = MEJORAS[i]
        linea = str(i + 1) + ". " + mejora["nombre"].ljust(24)
        linea = linea + str(mejora["precio"]).rjust(3) + "€"
        linea = linea + " | +" + str(mejora["bonus"]) + " avance/turno"
        print(linea)
    print("-" * ANCHO)
    print("Saldo disponible: " + str(saldo) + "€")

# Función para elegir una opcion de mejora
# Bucle infinito que no acaba hasta que se indica un número entre,
# 0 o el numero de mejoras
def pedir_opcion():
    while True:
        texto = input("Elige una mejora (0-" + str(len(MEJORAS)) + "): ").strip()
        if texto.isdecimal() and 0 <= int(texto) <= len(MEJORAS):
            return int(texto)
        print("Opción no válida. Escribe un número del 0 al " + str(len(MEJORAS)) + ".")

# Para comprobar si puede comprar la mejora, comprueba que al menos quede 1 euro de saldo,
# después de la compra para poder apostar
def puede_pagar(saldo, precio):
    return saldo - precio >= 1

# Función con bucle infinito para confirmar la compra de una mejora
# No sale hasta escoger una de las opciones tanto positivas como negativas
def confirmar_compra(mejora):
    while True:
        respuesta = input("¿Comprar " + mejora["nombre"] + " por " + str(mejora["precio"]) + "€? (s/n): ").strip().lower()
        if respuesta == "s" or respuesta == "si" or respuesta == "sí":
            return True
        if respuesta == "n" or respuesta == "no":
            return False
        print("Responde 's' o 'n'.")

# Funciona para la compra de mejora como librería, se llama desde main.py
# Se le pasa como parámetro el saldo, y devuelve saldo y mejora
# Hace bucle infinito hasta que se acepta o se cancela una compra
def comprar_mejora(saldo):
    while True:
        # Primero muestra una ventana con las mejoras
        mostrar_tienda(saldo)
        # Pide elegir una opción
        opcion = pedir_opcion()
        # Si es 0, no se compra mejora, devuelve saldo y None
        if opcion == 0:
            print("No compras ninguna mejora.")
            return saldo, None
        # Si no es 0, se ha escogido una mejora
        mejora = MEJORAS[opcion - 1]
        # Comprueba si le queda dinero para apostar después de comprar la mejora
        if not puede_pagar(saldo, mejora["precio"]):
            print("No puedes pagar " + mejora["nombre"] + ". Necesitas quedarte con al menos 1€ para apostar.")
        # Confirma la compra, descuenta en el saldo y devuelve saldo y mejora nuevos
        elif confirmar_compra(mejora):
            saldo = saldo - mejora["precio"]
            print("Has comprado " + mejora["nombre"] + " para tu caballo.")
            print("Bonus: +" + str(mejora["bonus"]) + " por turno. Saldo restante: " + str(saldo) + "€")
            return saldo, mejora
        # Si no se cumple ninguna, repite el bucle
        else:
            print("Compra cancelada.")
