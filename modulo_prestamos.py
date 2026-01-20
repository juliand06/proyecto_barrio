from config import *
from datetime import datetime, timedelta

def solicitar_prestamo(user):
   
    limpiar_pantalla()
    print("nueva solicitud de prestamo")
    h_lista = cargar_datos(ARCHIVO_HERRAMIENTAS)
    p_lista = cargar_datos(ARCHIVO_PRESTAMOS)
    

    for h in h_lista:
        if h['cantidad_disponible'] > 0:
            print(f"ID: {h['id']} | {h['nombre']} ({h.get('categoria', 'S/C')}) | Stock: {h['cantidad_disponible']}")
    
    try:
        hid = int(input("\nID de la herramienta a solicitar: "))
        h = next((h for h in h_lista if h['id'] == hid), None)
        
        if h and h['cantidad_disponible'] > 0:
            cant = int(input(f"¿Cuántas unidades de {h['nombre']}?: "))
            if cant <= h['cantidad_disponible']:
                id_p = max([p['id'] for p in p_lista]) + 1 if p_lista else 1
                dias = int(input("¿Por cuántos días la necesita?: "))
                obs = input("Observaciones/Uso que le dará: ")
                
                f_inicio = datetime.now().strftime("%Y-%m-%d")
                f_estimada = (datetime.now() + timedelta(days=dias)).strftime("%Y-%m-%d")

                nueva_solicitud = {
                    "id": id_p,
                    "id_usuario": user['id'],
                    "nombre_usuario": f"{user['nombres']} {user['apellidos']}",
                    "id_herramienta": hid,
                    "nombre_herramienta": h['nombre'],
                    "cantidad": cant,
                    "fecha_inicio": f_inicio,
                    "fecha_devolucion_estimada": f_estimada,
                    "estado": "pendiente",
                    "observaciones": obs
                }
                
                p_lista.append(nueva_solicitud)
                guardar_datos(ARCHIVO_PRESTAMOS, p_lista)
                print("\n Solicitud enviada. Espere la aprobación del Administrador."); registrar_log(f"solicitud: {user['nombres']} solicitó {h['nombre']}")
            else: print("Cantidad excede el stock.")
        else: print(" Herramienta no disponible.")
    except: print(" Datos inválidos.")
    pausar()

def gestionar_solicitudes_admin():
   
    limpiar_pantalla()
    print("gestion de solicitudes pendientes")
    p_lista = cargar_datos(ARCHIVO_PRESTAMOS)
    h_lista = cargar_datos(ARCHIVO_HERRAMIENTAS)
    
    pendientes = [p for p in p_lista if p['estado'] == "pendiente"]
    
    if not pendientes:
        print("No hay solicitudes esperando aprobación."); pausar(); return

    for p in pendientes:
        print(f"\nID Solicitud: {p['id']}")
        print(f"Vecino: {p['nombre_usuario']} | Herramienta: {p['nombre_herramienta']} (Cant: {p['cantidad']})")
        print(f"Plazo: {p['fecha_inicio']} hasta {p['fecha_devolucion_estimada']}")
        print(f"Obs: {p['observaciones']}")
        
        accion = input("\n¿Aprobar préstamo? (S: Sí / N: No / Enter: Saltar): ").lower()
        
        if accion == 's':
          
            h = next((h for h in h_lista if h['id'] == p['id_herramienta']), None)
            if h and h['cantidad_disponible'] >= p['cantidad']:
                # 2. AJUSTAR STOCK
                h['cantidad_disponible'] -= p['cantidad']
                p['estado'] = "activo"
                print(f"✅ Préstamo {p['id']} APROBADO y stock actualizado.")
                registrar_log(f"ADMIN: Aprobó préstamo ID {p['id']} a {p['nombre_usuario']}")
            else:
                print("error: Ya no hay stock suficiente para esta herramienta.")
                p['estado'] = "rechazado_sin_stock"
        
        elif accion == 'n':
            p['estado'] = "rechazado"
            print(f" Solicitud {p['id']} rechazada.")
            registrar_log(f"ADMIN: Rechazó préstamo ID {p['id']}")

    guardar_datos(ARCHIVO_PRESTAMOS, p_lista)
    guardar_datos(ARCHIVO_HERRAMIENTAS, h_lista)
    pausar()

def devolver_herramienta():
    
    limpiar_pantalla()
    p_lista = cargar_datos(ARCHIVO_PRESTAMOS)
    h_lista = cargar_datos(ARCHIVO_HERRAMIENTAS)
    
    activos = [p for p in p_lista if p['estado'] == 'activo']
    if not activos: print("No hay préstamos activos."); pausar(); return

    for p in activos:
        print(f"ID: {p['id']} | {p['nombre_usuario']} -> {p['nombre_herramienta']} ({p['cantidad']})")

    try:
        pid = int(input("\nID del préstamo a devolver: "))
        p = next((p for p in p_lista if p['id'] == pid), None)
        
        if p and p['estado'] == 'activo':
           
            p['estado'] = "devuelto"
            h = next((h for h in h_lista if h['id'] == p['id_herramienta']), None)
            if h: h['cantidad_disponible'] += p['cantidad']
            
            guardar_datos(ARCHIVO_PRESTAMOS, p_lista)
            guardar_datos(ARCHIVO_HERRAMIENTAS, h_lista)
            print(" Herramienta devuelta y stock restaurado."); registrar_log(f"devolucion: ID {pid}")
        else: print("ID no válido.")
    except: print(" Error.")
    pausar()