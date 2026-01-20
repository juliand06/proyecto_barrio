import json
import os
from datetime import datetime

ARCHIVO_USUARIOS = "usuarios.json"
ARCHIVO_HERRAMIENTAS = "herramientas.json"
ARCHIVO_PRESTAMOS = "prestamos.json"
ARCHIVO_LOGS = "logs.txt"

def cargar_datos(archivo):
    if os.path.exists(archivo):
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                return json.load(f)
        except: return []
    return []

def guardar_datos(archivo, datos):
    try:
        with open(archivo, 'w', encoding='utf-8') as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        return True
    except: return False

def eliminar_registro(archivo, campo_id, valor_id):
    datos= cargar_datos(archivo)
    inicial=len (datos)
    datos_nuevos = [item for item in datos if item.get(campo_id) != valor_id]

    if len (datos_nuevos) < inicial:
        return guardar_datos(archivo, datos_nuevos)
    return False

def registrar_log(mensaje):
    fecha = datetime.now().strftime("%H:%M:%S")
    with open(ARCHIVO_LOGS, 'a', encoding='utf-8') as f:
        f.write(f"[{fecha}] {mensaje}\n")

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar():
    input("\nPresiona Enter para continuar...")


