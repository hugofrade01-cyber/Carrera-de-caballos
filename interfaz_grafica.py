import os
import sys
import ast
import importlib.util
import tkinter as tk
from tkinter import messagebox
CARPETA = os.path.dirname(os.path.abspath(__file__))
MODULOS = [("apuestas", ["apuestas"]), ("interfaz", ["interfaz"]), ("tienda", ["tienda"]), ("estadisticas", ["estadisticas", "estadistica"]), ("carrera", ["carrera"])]
FUNCIONES = ["obtener_caballos", "obtener_mejoras", "puede_pagar", "calcular_premio", "crear_distancias", "avanzar_turno", "hay_llegada", "obtener_ganador", "obtener_lider", "crear_estadisticas", "registrar_partida", "calcular_porcentaje", "caballo_favorito"]
SALDO_INICIAL = 100
META = 30
PAUSA_MS = 500
COLORES = ["#e74c3c", "#2980b9", "#f39c12", "#8e44ad", "#16a085"]
X_SALIDA = 180
X_META = 720
ARRIBA = 28
ALTO_CARRIL = 60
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
def cargar_desde_modulos():
    funciones = {}
    for nombre_modulo, posibles_archivos in MODULOS:
        modulo = cargar_modulo(nombre_modulo, posibles_archivos)
        for nombre in FUNCIONES:
            if hasattr(modulo, nombre) and nombre not in funciones:
                funciones[nombre] = getattr(modulo, nombre)
        if nombre_modulo == "tienda" and "obtener_mejoras" not in funciones and hasattr(modulo, "MEJORAS"):
            funciones["obtener_mejoras"] = lambda mejoras=modulo.MEJORAS: mejoras
    return funciones
def cargar_desde_juego_completo():
    ruta = os.path.join(CARPETA, "juego_completo.py")
    with open(ruta, encoding="utf-8") as archivo:
        arbol = ast.parse(archivo.read())
    arbol.body = [nodo for nodo in arbol.body if not isinstance(nodo, ast.Expr)]
    espacio = {"__name__": "juego_completo"}
    exec(compile(arbol, ruta, "exec"), espacio)
    return espacio
def cargar_logica():
    try:
        funciones = cargar_desde_modulos()
    except ImportError:
        funciones = cargar_desde_juego_completo()
    faltan = []
    for nombre in FUNCIONES:
        if nombre not in funciones:
            faltan.append(nombre)
    if len(faltan) > 0:
        raise ImportError("Faltan estas funciones: " + ", ".join(faltan))
    return funciones
print("Cargando el juego desde: " + CARPETA)
try:
    LOGICA = cargar_logica()
except Exception as error:
    print("ERROR al cargar el juego: " + str(error))
    raiz = tk.Tk()
    raiz.withdraw()
    raiz.attributes("-topmost", True)
    messagebox.showerror(parent=raiz, title="No se encuentra el juego", message="Guarda este archivo en la carpeta proyecto_carrera_caballos, junto a Apuestas.py, tienda.py, carrera.py, interfaz.py y estadistica.py.\n\n" + str(error))
    sys.exit(1)
obtener_caballos = LOGICA["obtener_caballos"]
obtener_mejoras = LOGICA["obtener_mejoras"]
puede_pagar = LOGICA["puede_pagar"]
calcular_premio = LOGICA["calcular_premio"]
crear_distancias = LOGICA["crear_distancias"]
avanzar_turno = LOGICA["avanzar_turno"]
hay_llegada = LOGICA["hay_llegada"]
obtener_ganador = LOGICA["obtener_ganador"]
obtener_lider = LOGICA["obtener_lider"]
crear_estadisticas = LOGICA["crear_estadisticas"]
registrar_partida = LOGICA["registrar_partida"]
calcular_porcentaje = LOGICA["calcular_porcentaje"]
caballo_favorito = LOGICA["caballo_favorito"]
CABALLOS = obtener_caballos()
MEJORAS = obtener_mejoras()
estado = {}
ui = {}
def reiniciar_estado():
    estado["saldo"] = SALDO_INICIAL
    estado["stats"] = crear_estadisticas(SALDO_INICIAL)
    estado["distancias"] = crear_distancias(CABALLOS)
    estado["caballo"] = ""
    estado["apuesta"] = 0
    estado["multiplicador"] = 0
    estado["mejora"] = None
    estado["turno"] = 0
    estado["en_carrera"] = False
def formatear(numero):
    if numero == int(numero):
        return str(int(numero))
    return str(round(numero, 2))
def mejora_seleccionada():
    indice = ui["var_mejora"].get()
    if indice < 0:
        return None
    return MEJORAS[indice]
def precio_mejora():
    mejora = mejora_seleccionada()
    if mejora is None:
        return 0
    return mejora["precio"]
def maximo_apuesta():
    return max(estado["saldo"] - precio_mejora(), 0)
def caballo_seleccionado():
    for caballo in CABALLOS:
        if caballo["nombre"] == ui["var_caballo"].get():
            return caballo
    return None
def actualizar_marcador():
    ui["etiqueta_saldo"].config(text="Saldo: " + str(estado["saldo"]) + "€")
    ui["etiqueta_jugadas"].config(text="Carreras jugadas: " + str(estado["stats"]["jugadas"]))
    ui["etiqueta_maximo"].config(text="Máximo para apostar: " + str(maximo_apuesta()) + "€")
def actualizar_botones():
    for control in ui["controles"]:
        if estado["en_carrera"]:
            control.config(state="disabled")
        elif estado["saldo"] < 1 and control not in (ui["boton_stats"], ui["boton_nueva"]):
            control.config(state="disabled")
        else:
            control.config(state="normal")
def all_in():
    ui["entrada_apuesta"].delete(0, tk.END)
    ui["entrada_apuesta"].insert(0, str(maximo_apuesta()))
def anadir_evento(texto):
    ui["lista_eventos"].insert(tk.END, texto)
    ui["lista_eventos"].see(tk.END)
def centro_carril(indice):
    return ARRIBA + indice * ALTO_CARRIL + ALTO_CARRIL // 2
def dibujar_pista_fija():
    canvas = ui["canvas"]
    abajo = ARRIBA + len(CABALLOS) * ALTO_CARRIL
    canvas.create_text(X_SALIDA, 14, text="SALIDA", font=("Arial", 9, "bold"))
    canvas.create_text(X_META, 14, text="META", font=("Arial", 10, "bold"), fill="red")
    for i in range(len(CABALLOS) + 1):
        y = ARRIBA + i * ALTO_CARRIL
        canvas.create_line(X_SALIDA, y, X_META + 70, y, fill="#a5d6a7")
    canvas.create_line(X_SALIDA, ARRIBA, X_SALIDA, abajo, width=2)
    canvas.create_line(X_META, ARRIBA, X_META, abajo, width=3, fill="red", dash=(6, 3))
def dibujar_caballos():
    canvas = ui["canvas"]
    canvas.delete("movil")
    for i in range(len(CABALLOS)):
        nombre = CABALLOS[i]["nombre"]
        color = COLORES[i % len(COLORES)]
        distancia = estado["distancias"][nombre]
        x = X_SALIDA + min(distancia, META) * (X_META - X_SALIDA) / META
        y = centro_carril(i)
        etiqueta = nombre
        if nombre == estado["caballo"]:
            etiqueta = "★ " + nombre
        canvas.create_text(10, y, text=etiqueta, anchor="w", font=("Arial", 10, "bold"), fill=color, tags="movil")
        canvas.create_line(X_SALIDA, y, x, y, fill=color, width=6, tags="movil")
        canvas.create_oval(x - 13, y - 13, x + 13, y + 13, fill=color, outline="black", width=2, tags="movil")
        canvas.create_text(x, y, text=str(i + 1), fill="white", font=("Arial", 10, "bold"), tags="movil")
        canvas.create_text(X_META + 40, y, text=formatear(distancia) + "/" + str(META), tags="movil")
def empezar_carrera():
    if estado["en_carrera"]:
        return
    caballo = caballo_seleccionado()
    mejora = mejora_seleccionada()
    if mejora is not None and not puede_pagar(estado["saldo"], mejora["precio"]):
        messagebox.showwarning("Tienda", "No puedes pagar " + mejora["nombre"] + ". Necesitas quedarte con al menos 1€ para apostar.")
        return
    texto = ui["entrada_apuesta"].get().strip()
    if not texto.isdecimal() or int(texto) < 1:
        messagebox.showwarning("Apuesta", "Introduce un número entero positivo, sin letras ni decimales.")
        return
    if int(texto) > maximo_apuesta():
        messagebox.showwarning("Apuesta", "No tienes suficiente saldo. Máximo: " + str(maximo_apuesta()) + "€.")
        return
    estado["apuesta"] = int(texto)
    estado["saldo"] = estado["saldo"] - precio_mejora() - estado["apuesta"]
    estado["caballo"] = caballo["nombre"]
    estado["multiplicador"] = caballo["multiplicador"]
    estado["mejora"] = mejora
    estado["distancias"] = crear_distancias(CABALLOS)
    estado["turno"] = 0
    estado["en_carrera"] = True
    ui["lista_eventos"].delete(0, tk.END)
    ui["etiqueta_resultado"].config(text="")
    anadir_evento("¡Salida! Apuestas " + str(estado["apuesta"]) + "€ a " + caballo["nombre"] + " (premio x" + str(caballo["multiplicador"]) + ")")
    if mejora is not None:
        anadir_evento(caballo["nombre"] + " corre con " + mejora["nombre"] + " (+" + str(mejora["bonus"]) + " por turno)")
    actualizar_marcador()
    actualizar_botones()
    dibujar_caballos()
    ui["ventana"].after(PAUSA_MS, siguiente_turno)
def siguiente_turno():
    bonus = 0
    if estado["mejora"] is not None:
        bonus = estado["mejora"]["bonus"]
    estado["turno"] = estado["turno"] + 1
    mensajes = avanzar_turno(estado["distancias"], CABALLOS, estado["caballo"], bonus)
    dibujar_caballos()
    ui["etiqueta_lider"].config(text="Va en cabeza: " + obtener_lider(estado["distancias"]))
    if len(mensajes) == 0:
        anadir_evento("Turno " + str(estado["turno"]) + ": sin incidencias")
    for mensaje in mensajes:
        anadir_evento("Turno " + str(estado["turno"]) + ": " + mensaje)
    if hay_llegada(estado["distancias"], META):
        terminar_carrera()
    else:
        ui["ventana"].after(PAUSA_MS, siguiente_turno)
def terminar_carrera():
    ganador = obtener_ganador(estado["distancias"])
    apuesta = estado["apuesta"]
    premio = calcular_premio(apuesta, estado["multiplicador"])
    resultado = registrar_partida(estado["stats"], estado["caballo"], ganador, apuesta, premio)
    if resultado == "ganada":
        estado["saldo"] = estado["saldo"] + premio
        texto = "¡Gana " + ganador + "! Has acertado y cobras " + str(premio) + "€."
        color = "#27ae60"
    elif resultado == "empate":
        estado["saldo"] = estado["saldo"] + apuesta
        texto = "¡Empate! Recuperas tu apuesta de " + str(apuesta) + "€."
        color = "#2980b9"
    else:
        texto = "Gana " + ganador + ". Tu caballo " + estado["caballo"] + " no ha ganado: pierdes " + str(apuesta) + "€."
        color = "#c0392b"
    estado["en_carrera"] = False
    ui["var_mejora"].set(-1)
    ui["etiqueta_resultado"].config(text=texto, fg=color)
    anadir_evento("RESULTADO: " + texto)
    actualizar_marcador()
    actualizar_botones()
    if estado["saldo"] < 1:
        messagebox.showinfo("Sin saldo", texto + "\n\nTe has quedado sin saldo. Consulta tus estadísticas o pulsa 'Nueva partida'.")
    else:
        messagebox.showinfo("Resultado", texto + "\n\nSaldo actual: " + str(estado["saldo"]) + "€")
def con_signo(numero):
    if numero >= 0:
        return "+" + str(numero) + "€"
    return str(numero) + "€"
def mostrar_estadisticas():
    stats = estado["stats"]
    filas = [
        ("Carreras jugadas", str(stats["jugadas"])),
        ("Ganadas", str(stats["ganadas"])),
        ("Perdidas", str(stats["perdidas"])),
        ("Empates", str(stats["empates"])),
        ("Porcentaje de acierto", str(calcular_porcentaje(stats["ganadas"], stats["jugadas"])) + "%"),
        ("Caballo favorito", caballo_favorito(stats)),
        ("Dinero ganado en apuestas", "+" + str(stats["dinero_ganado"]) + "€"),
        ("Dinero perdido en apuestas", "-" + str(stats["dinero_perdido"]) + "€"),
        ("Mejor premio cobrado", str(stats["mejor_premio"]) + "€"),
        ("Saldo inicial", str(stats["saldo_inicial"]) + "€"),
        ("Saldo actual", str(estado["saldo"]) + "€"),
        ("Balance total", con_signo(estado["saldo"] - stats["saldo_inicial"])),
    ]
    ventana = tk.Toplevel(ui["ventana"])
    ventana.title("Estadísticas")
    ventana.resizable(False, False)
    tk.Label(ventana, text="RESUMEN DE LA SESIÓN", font=("Arial", 13, "bold")).grid(row=0, column=0, columnspan=2, pady=10, padx=20)
    for i in range(len(filas)):
        tk.Label(ventana, text=filas[i][0] + ":", anchor="w").grid(row=i + 1, column=0, sticky="w", padx=(20, 10))
        tk.Label(ventana, text=filas[i][1], anchor="e", font=("Arial", 10, "bold")).grid(row=i + 1, column=1, sticky="e", padx=(10, 20))
    tk.Button(ventana, text="Cerrar", command=ventana.destroy, width=12).grid(row=len(filas) + 1, column=0, columnspan=2, pady=12)
def nueva_partida():
    if not messagebox.askyesno("Nueva partida", "Se borrarán el saldo y las estadísticas actuales.\n¿Empezar de nuevo con " + str(SALDO_INICIAL) + "€?"):
        return
    reiniciar_estado()
    ui["var_mejora"].set(-1)
    ui["entrada_apuesta"].delete(0, tk.END)
    ui["lista_eventos"].delete(0, tk.END)
    ui["etiqueta_resultado"].config(text="")
    ui["etiqueta_lider"].config(text="Va en cabeza: -")
    dibujar_caballos()
    actualizar_marcador()
    actualizar_botones()
def construir_panel(panel):
    marco_caballos = tk.LabelFrame(panel, text="1. Elige tu caballo", padx=8, pady=5)
    marco_caballos.pack(fill="x")
    ui["var_caballo"] = tk.StringVar(value=CABALLOS[0]["nombre"])
    for caballo in CABALLOS:
        texto = caballo["nombre"] + "  ·  " + caballo["perfil"] + "  ·  premio x" + str(caballo["multiplicador"])
        boton = tk.Radiobutton(marco_caballos, text=texto, variable=ui["var_caballo"], value=caballo["nombre"], anchor="w")
        boton.pack(fill="x")
        ui["controles"].append(boton)
    marco_tienda = tk.LabelFrame(panel, text="2. Tienda de mejoras (opcional)", padx=8, pady=5)
    marco_tienda.pack(fill="x", pady=8)
    ui["var_mejora"] = tk.IntVar(value=-1)
    opciones = [(-1, "Ninguna")]
    for i in range(len(MEJORAS)):
        opciones.append((i, MEJORAS[i]["nombre"] + "  ·  " + str(MEJORAS[i]["precio"]) + "€  ·  +" + str(MEJORAS[i]["bonus"]) + "/turno"))
    for valor, texto in opciones:
        boton = tk.Radiobutton(marco_tienda, text=texto, variable=ui["var_mejora"], value=valor, anchor="w", command=actualizar_marcador)
        boton.pack(fill="x")
        ui["controles"].append(boton)
    marco_apuesta = tk.LabelFrame(panel, text="3. Tu apuesta", padx=8, pady=5)
    marco_apuesta.pack(fill="x")
    fila = tk.Frame(marco_apuesta)
    fila.pack(fill="x")
    ui["entrada_apuesta"] = tk.Entry(fila, width=10, font=("Arial", 12))
    ui["entrada_apuesta"].pack(side="left")
    tk.Label(fila, text="€").pack(side="left")
    ui["boton_allin"] = tk.Button(fila, text="ALL-IN", command=all_in, bg="#c0392b", fg="white", font=("Arial", 9, "bold"))
    ui["boton_allin"].pack(side="left", padx=8)
    ui["etiqueta_maximo"] = tk.Label(marco_apuesta, fg="gray30")
    ui["etiqueta_maximo"].pack(anchor="w", pady=(4, 0))
    ui["boton_correr"] = tk.Button(panel, text="¡EMPEZAR CARRERA!", command=empezar_carrera, bg="#27ae60", fg="white", font=("Arial", 12, "bold"), pady=6)
    ui["boton_correr"].pack(fill="x", pady=(12, 4))
    ui["boton_stats"] = tk.Button(panel, text="Ver estadísticas", command=mostrar_estadisticas)
    ui["boton_stats"].pack(fill="x", pady=2)
    ui["boton_nueva"] = tk.Button(panel, text="Nueva partida", command=nueva_partida)
    ui["boton_nueva"].pack(fill="x", pady=2)
    ui["controles"].extend([ui["entrada_apuesta"], ui["boton_allin"], ui["boton_correr"], ui["boton_stats"], ui["boton_nueva"]])
def construir_zona_carrera(zona):
    alto = ARRIBA + len(CABALLOS) * ALTO_CARRIL + 10
    ui["canvas"] = tk.Canvas(zona, width=X_META + 85, height=alto, bg="#e8f5e9", highlightthickness=1, highlightbackground="gray")
    ui["canvas"].pack()
    ui["etiqueta_lider"] = tk.Label(zona, text="Va en cabeza: -", font=("Arial", 11, "bold"))
    ui["etiqueta_lider"].pack(anchor="w", pady=(6, 0))
    ui["etiqueta_resultado"] = tk.Label(zona, text="", font=("Arial", 12, "bold"), wraplength=780, justify="left")
    ui["etiqueta_resultado"].pack(anchor="w", pady=4)
    tk.Label(zona, text="Eventos de la carrera:").pack(anchor="w")
    marco_lista = tk.Frame(zona)
    marco_lista.pack(fill="both", expand=True)
    barra = tk.Scrollbar(marco_lista)
    barra.pack(side="right", fill="y")
    ui["lista_eventos"] = tk.Listbox(marco_lista, height=9, yscrollcommand=barra.set, font=("Consolas", 10))
    ui["lista_eventos"].pack(side="left", fill="both", expand=True)
    barra.config(command=ui["lista_eventos"].yview)
def construir_ventana():
    ventana = tk.Tk()
    ventana.title("La Carrera de Caballos")
    ventana.resizable(False, False)
    ui["ventana"] = ventana
    ui["controles"] = []
    cabecera = tk.Frame(ventana, bg="#2c3e50", padx=12, pady=8)
    cabecera.pack(fill="x")
    tk.Label(cabecera, text="LA CARRERA DE CABALLOS", bg="#2c3e50", fg="white", font=("Arial", 16, "bold")).pack(side="left")
    ui["etiqueta_jugadas"] = tk.Label(cabecera, bg="#2c3e50", fg="white", font=("Arial", 11))
    ui["etiqueta_jugadas"].pack(side="right", padx=10)
    ui["etiqueta_saldo"] = tk.Label(cabecera, bg="#2c3e50", fg="#f1c40f", font=("Arial", 13, "bold"))
    ui["etiqueta_saldo"].pack(side="right", padx=10)
    cuerpo = tk.Frame(ventana, padx=10, pady=10)
    cuerpo.pack(fill="both", expand=True)
    panel = tk.Frame(cuerpo)
    panel.grid(row=0, column=0, sticky="n", padx=(0, 12))
    zona = tk.Frame(cuerpo)
    zona.grid(row=0, column=1, sticky="n")
    construir_panel(panel)
    construir_zona_carrera(zona)
reiniciar_estado()
construir_ventana()
dibujar_pista_fija()
dibujar_caballos()
actualizar_marcador()
actualizar_botones()
print("Ventana del juego abierta. Si no la ves, búscala en la barra de tareas.")
ui["ventana"].lift()
ui["ventana"].attributes("-topmost", True)
ui["ventana"].after(1500, lambda: ui["ventana"].attributes("-topmost", False))
ui["ventana"].focus_force()
ui["ventana"].mainloop()
