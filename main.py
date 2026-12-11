import os
import sys
import importlib.util

# Obtiene la ruta de la carpeta actual donde están todos los módulos del proyecto
CARPETA = os.path.dirname(os.path.abspath(__file__))

# Busca y carga dinámicamente cada archivo .py del proyecto por su nombre
def cargar_modulo(nombre, posibles_archivos):
    for archivo in os.listdir(CARPETA):
        base, extension = os.path.splitext(archivo)
        if extension.lower() == ".py" and base.lower() in posibles_archivos:
            especificacion = importlib.util.spec_from_file_location(nombre, os.path.join(CARPETA, archivo))
            modulo = importlib.util.module_from_spec(especificacion)
            sys.modules[nombre] = modulo
            especificacion.loader.exec_module(modulo)
            return modulo
    raise ImportError("No se encuentra el archivo de " + nombre + " en " + CARPETA)

# Carga los 5 módulos que componen el juego
apuestas = cargar_modulo("apuestas", ["apuestas"])
interfaz = cargar_modulo("interfaz", ["interfaz"])
tienda = cargar_modulo("tienda", ["tienda"])
estadisticas = cargar_modulo("estadisticas", ["estadisticas", "estadistica"])
carrera = cargar_modulo("carrera", ["carrera"])

# Bucle principal que controla toda la partida de principio a fin
def jugar():
    interfaz.preparar_pantalla()
    nombre_usuario = input("Introduce tu nombre: ").strip()
    if nombre_usuario == "":
        nombre_usuario = "Jugador"  # Nombre por defecto si se deja vacío
    saldo = 100  # Saldo inicial del jugador
    stats = estadisticas.crear_estadisticas(saldo)
    seguir = True

    # Repite carreras mientras el jugador quiera seguir y tenga al menos 1€ de saldo
    while seguir and saldo >= 1:
        interfaz.preparar_pantalla()
        print("Hola " + nombre_usuario + ", tu saldo actual es: " + str(saldo) + "€")
        
        # Fase 1: Tienda de mejoras
        saldo, mejora = tienda.comprar_mejora(saldo)
        
        # Fase 2: Selección de caballo y apuesta
        caballo_elegido, apuesta, multiplicador = apuestas.realizar_apuesta(saldo)
        saldo = saldo - apuesta
        
        # Fase 3: Simulación de la carrera
        ganador = carrera.simular_carrera(caballo_elegido, mejora)
        
        # Fase 4: Cálculo de premios y actualización de saldo/estadísticas
        premio = apuestas.calcular_premio(apuesta, multiplicador)
        resultado = estadisticas.registrar_partida(stats, caballo_elegido, ganador, apuesta, premio)
        if resultado == "ganada":
            saldo = saldo + premio
        elif resultado == "empate":
            saldo = saldo + apuesta  # Devuelve lo apostado en caso de empate
        
        # Fase 5: Mostrar resultado y preguntar si quiere jugar otra ronda
        interfaz.mostrar_resultado(ganador, caballo_elegido, premio)
        print("Tu saldo actual es: " + str(saldo) + "€")
        if saldo < 1:
            print("Te has quedado sin saldo. Fin del juego.")
        else:
            respuesta = input("¿Quieres jugar otra carrera? (s/n): ").strip().lower()
            seguir = respuesta == "s" or respuesta == "si" or respuesta == "sí"
            
    # Al salir del juego, muestra el resumen final de estadísticas
    estadisticas.mostrar_resumen(stats, saldo)
    interfaz.esperar_tecla()

# Arranca el programa
jugar()