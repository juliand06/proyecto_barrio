from config import *

def menu_herramientas(rol):
    
    while True:
        limpiar_pantalla()
        print(f"gestion de herramientas ({rol.upper()}) ===")
        if rol == "administrador":
            print("1. Agregar Nueva Herramienta")
            print("2. Listar Inventario Completo")
            print("3. Buscar Herramienta (ID/nombre)")
            print("4. Actualizar Datos de Herramienta")
            print("5. eliminar herramienta")
            print("0. Volver al Menú Principal")
            op = input("\nSeleccione una opción: ")
            
            if op == "1": agregar_herramienta()
            elif op == "2": listar_herramientas()
            elif op == "3": buscar_herramienta()
            elif op == "4": actualizar_herramienta()
            elif op == "5": eliminar_herramienta()
            elif op == "0": break
        else:
        
            print("1. Ver Disponibilidad y Poseedores")
            print("2. Buscar una Herramienta")
            print("0. Volver")
            op = input("\nSeleccione una opción: ")
            
            if op == "1": listar_herramientas()
            elif op == "2": buscar_herramienta()
            elif op == "0": break



def agregar_herramienta():

    limpiar_pantalla()
    print("registrar herramienta")
    h_lista = cargar_datos(ARCHIVO_HERRAMIENTAS)
    
    nuevo_id = max([h['id'] for h in h_lista]) + 1 if h_lista else 1
    nombre = input("Nombre de la herramienta: ").strip()
    
    if any (h["nombre"].lower() == nombre.lower() for h in h_lista):
        print(f"\n error: '{nombre}' ya existe en el sistema")
        pausar(); return
    
    categoria= input("categoria (ej: jardineria, construccion):").strip()
    try:
        cantidad = int(input("Cantidad total que ingresa al barrio: "))
        
        nueva_h = {
            "id": nuevo_id,
            "nombre": nombre,
            "cantidad_total": cantidad,
            "cantidad_disponible": cantidad,
            "categoria_herramienta": categoria, 
            "estado": "activa"
        }
        
        h_lista.append(nueva_h)
        if guardar_datos(ARCHIVO_HERRAMIENTAS, h_lista):
            print(f"\n Herramienta '{nombre}' registrada con ID: {nuevo_id}")
            registrar_log(f"admin: Agregó herramienta '{nombre}' (ID: {nuevo_id})")
    except ValueError:
        print(" Error: La cantidad debe ser un número entero.")
    pausar()

def listar_herramientas():
   
    limpiar_pantalla()
    h_lista = cargar_datos(ARCHIVO_HERRAMIENTAS)
    p_lista = cargar_datos(ARCHIVO_PRESTAMOS)
    
    print(f"{'ID':<5} {'Nombre':<20} {'Stock':<10} {'Estado'}")
    print("-" * 50)
    
    for h in h_lista:
        print(f"{h['id']:<5} {h['nombre']:<20} {h['cantidad_disponible']}/{h['cantidad_total']:<8} {h['estado']}")
        

        poseedores = [p['nombre_usuario'] for p in p_lista if p['id_herramienta'] == h['id'] and p['estado'] == 'activo']
        if poseedores:
            print(f"  En posesión de: {', '.join(poseedores)}")
    
    pausar()

def buscar_herramienta():

    limpiar_pantalla()
    h_lista = cargar_datos(ARCHIVO_HERRAMIENTAS)
    criterio = input("Ingrese el nombre o ID a buscar: ").lower()
    
    print("\n--- RESULTADOS ---")
    encontrada = False
    for h in h_lista:
        if criterio == str(h['id']) or criterio in h['nombre'].lower():
            print(f"[{h['id']}] {h['nombre']} | Disp: {h['cantidad_disponible']} | Estado: {h['estado']}")
            encontrada = True
    
    if not encontrada:
        print(" No se encontraron coincidencias.")
    pausar()

def actualizar_herramienta():
    """SOLO ADMIN: Modifica datos existentes de una herramienta"""
    limpiar_pantalla()
    print("actualizar datos")
    h_lista = cargar_datos(ARCHIVO_HERRAMIENTAS)
    
    try:
        hid = int(input("Ingrese el ID de la herramienta a editar: "))
        h = next((h for h in h_lista if h['id'] == hid), None)
        
        if h:
            print(f"\nEditando: {h['nombre']}")
            print("1. Modificar Nombre\n2. Modificar Cantidad Total\n3. Cambiar Estado")
            sub_op = input("Seleccione: ")
            
            if sub_op == "1":
                h['nombre'] = input("Nuevo nombre: ")
                print("✅ Nombre actualizado.")
            elif sub_op == "2":
                nueva_cant = int(input("Nueva cantidad total: "))
                
                diff = nueva_cant - h['cantidad_total']
                h['cantidad_total'] = nueva_cant
                h['cantidad_disponible'] += diff
                print("✅ Stock actualizado.")
            elif sub_op == "3":
                print("Estados: activa, mantenimiento, baja")
                h['estado'] = input("Nuevo estado: ").lower()
                print("✅ Estado actualizado.")
            
            guardar_datos(ARCHIVO_HERRAMIENTAS, h_lista)
            registrar_log(f"ADMIN: Actualizó datos de herramienta ID {hid}")
        else:
            print(" ID no encontrado.")
    except ValueError:
        print(" Error de entrada.")
    pausar()

def eliminar_herramienta():
    herramientas = cargar_datos(ARCHIVO_HERRAMIENTAS)
    hid = input("nombre de herrramienta: ")
    herramientas = [u for u in herramientas if u['nombre'] != hid]
    guardar_datos(ARCHIVO_HERRAMIENTAS, herramientas)
    registrar_log(f"ADMIN: herramienta eliminada {hid}")
    print(" Proceso realizado."); pausar()