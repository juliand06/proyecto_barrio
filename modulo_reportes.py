from config import *
from datetime import datetime

def menu_reportes():
    while True:
        limpiar_pantalla()
        print("sistema de reports y consulta")
        print("1. Herramientas con stock bajo (< 5 unidades)")
        print("2. Ver Préstamos Activos y Vencidos")
        print("3. Historial de préstamos de un usuario")
        print("4. Ranking: Herramientas más solicitadas")
        print("5. Ranking: Usuarios con más préstamos")
        print("6. Ver Registro de Eventos (Logs)")
        print("0. Volver")
        op = input("\nSeleccione una opción: ")
        
        if op == "1": reportar_stock_bajo()
        elif op == "2": reportar_prestamos_estados()
        elif op == "3": historial_por_usuario()
        elif op == "4": herramientas_top()
        elif op == "5": usuarios_top()
        elif op == "6": 
            if os.path.exists(ARCHIVO_LOGS):
                with open(ARCHIVO_LOGS, 'r', encoding='utf-8') as f: print(f.read())
            pausar()
        elif op == "0": break


def reportar_stock_bajo():
    limpiar_pantalla()
    h_lista = cargar_datos(ARCHIVO_HERRAMIENTAS)
    print("stock critico")
    encontrados = False
    for h in h_lista:
        if h['cantidad_disponible'] < 5:
            print(f"ID: {h['id']} | {h['nombre']}: Solo quedan {h['cantidad_disponible']} unidades.")
            encontrados = True
    if not encontrados: print("Todo el stock está en niveles normales.")
    pausar()


def reportar_prestamos_estados():
    limpiar_pantalla()
    p_lista = cargar_datos(ARCHIVO_PRESTAMOS)
    fecha_hoy = datetime.now()
    
    print("estado de prestamos")
    for p in p_lista:
        if p['estado'] == 'activo':

            vencido_str = ""
            if 'fecha_vencimiento' in p:
                f_venc = datetime.strptime(p['fecha_vencimiento'], "%Y-%m-%d")
                if f_venc < fecha_hoy:
                    vencido_str = "vencido"
            
            print(f"[{p['estado'].upper()}] {vencido_str} {p['nombre_usuario']} tiene {p['nombre_herramienta']}")
    pausar()


def historial_por_usuario():
    limpiar_pantalla()
    p_lista = cargar_datos(ARCHIVO_PRESTAMOS)
    nombre = input("Ingrese el nombre del usuario a consultar: ").lower()
    
    print(f"--- HISTORIAL DE: {nombre.upper()} ---")
    encontrados = [p for p in p_lista if nombre in p['nombre_usuario'].lower()]
    
    if encontrados:
        for e in encontrados:
            print(f"- {e['nombre_herramienta']} | Estado: {e['estado']} | ID: {e['id']}")
    else:
        print("No se encontraron registros para ese usuario.")
    pausar()


def herramientas_top():
    limpiar_pantalla()
    p_lista = cargar_datos(ARCHIVO_PRESTAMOS)
    conteo = {}
    for p in p_lista:
        conteo[p['nombre_herramienta']] = conteo.get(p['nombre_herramienta'], 0) + 1
    
    print("herramientas mas solicitadas")
    ranking = sorted(conteo.items(), key=lambda x: x[1], reverse=True)
    for h, c in ranking:
        print(f"{h}: {c} solicitudes")
    pausar()


def usuarios_top():
    limpiar_pantalla()
    p_lista = cargar_datos(ARCHIVO_PRESTAMOS)
    conteo = {}
    for p in p_lista:
        conteo[p['nombre_usuario']] = conteo.get(p['nombre_usuario'], 0) + 1
    
    print(" usuarios mas activos")
    ranking = sorted(conteo.items(), key=lambda x: x[1], reverse=True)
    for u, c in ranking:
        print(f"{u}: {c} préstamos realizados")
    pausar()