from config import *

def menu_usuarios(rol, usuario_actual):
    while True:
        limpiar_pantalla()
        print(f"gestion de vecinos (Rol: {rol})")
        if rol == "administrador":
            print("1. Crear Vecino\n2. Listar Vecinos (Admin)\n3. Eliminar Vecino \n4. buscar vecino\n0. Volver")
            op = input(">> ")
            if op == "1": crear_usuario()
            elif op == "2": listar_usuarios(False)
            elif op == "3": eliminar_usuario()
            elif op == "4": buscar_usuario_perfil()
            elif op == "0": break
        else:
            print("1. Ver mi Perfil\n2. Directorio de Vecinos\n0. Volver")
            op = input(">> ")
            if op == "1": buscar_usuario_perfil(usuario_actual['id'])
            elif op == "2": listar_usuarios(True)
            elif op == "0": break

def crear_usuario():
    usuarios = cargar_datos(ARCHIVO_USUARIOS)
    nid = max([u['id'] for u in usuarios]) + 1 if usuarios else 1
    nom = input("Nombre: "); ape = input("Apellido: ")
    tipo = "administrador" if input("¿Es admin? (s/n): ").lower() == 's' else "residente"
    cedula = int(input("Cedula: "))
    usuarios.append({"id": nid, "nombres": nom, "apellidos": ape, "tipo_usuario": tipo, "cedula": cedula})
    guardar_datos(ARCHIVO_USUARIOS, usuarios)
    registrar_log(f"ADMIN: Creado usuario ID {nid}")

def listar_usuarios(resumido):
    usuarios = cargar_datos(ARCHIVO_USUARIOS)
    for u in usuarios:
        if resumido: print(f"Vecino: {u['nombres']} {u['apellidos']}")
        else: print(f"ID: {u['id']} | {u['nombres']} {u['apellidos']} | Rol: {u['tipo_usuario']}")
    pausar()

def buscar_usuario_perfil():
    usuarios = cargar_datos(ARCHIVO_USUARIOS)
    ucedula = int(input("escriba la cedula que esta buscando: "))
    u = next((u for u in usuarios if u['cedula'] == ucedula), None)
    if u: print(f"\n--- MI PERFIL ---\nID: {u['cedula']}\nNombre: {u['nombres']} {u['apellidos']}\nRol: {u['tipo_usuario']}")
    pausar()

def eliminar_usuario():
    usuarios = cargar_datos(ARCHIVO_USUARIOS)
    uid = int(input("Cedula a eliminar: "))
    usuarios = [u for u in usuarios if u['cedula'] != uid]
    guardar_datos(ARCHIVO_USUARIOS, usuarios)
    registrar_log(f"ADMIN: Eliminado usuario ID {uid}")
    print("✅ Proceso realizado."); pausar()