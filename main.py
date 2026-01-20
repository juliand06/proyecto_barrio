from config import *
import modulo_usuarios, modulo_herramientas, modulo_prestamos, modulo_reportes

def login():
    usuarios = cargar_datos(ARCHIVO_USUARIOS)
    if not usuarios:
        admin = {"id": 1, "nombres": "Admin", "apellidos": "Principal", "tipo_usuario": "administrador", "cedula": 123}
        guardar_datos(ARCHIVO_USUARIOS, [admin])
        usuarios = [admin]

    limpiar_pantalla()
    
    
    print("    SISTEMA BARRIAL DE HERRAMIENTAS")
    
    try:
        ucedula = int(input("Ingrese la cedula del Usuario: "))
        u = next((u for u in usuarios if u['cedula'] == ucedula), None)
        
        if not u:
            print(" ID no reconocido."); pausar(); return

        while True:
            limpiar_pantalla()
            print(f"SESIÓN: {u['nombres']} | Rol: {u['tipo_usuario']}")
            if u['tipo_usuario'] == "administrador":
                print("1. Vecinos\n2. Herramientas\n3. Aprobar Préstamos\n4. Reportes y Logs\n0. Salir")
                op = input(">> ")
                if op == "1": modulo_usuarios.menu_usuarios("administrador", u)
                elif op == "2": modulo_herramientas.menu_herramientas("administrador")
                elif op == "3": modulo_prestamos.gestionar_solicitudes_admin()
                elif op == "4": modulo_reportes.menu_reportes()
                elif op == "0": break
            else:
                print("1. Mi Perfil y Vecinos\n2. Consultar Stock\n3. Solicitar Préstamo\n0. Salir")
                op = input(">> ")
                if op == "1": modulo_usuarios.menu_usuarios("residente", u)
                elif op == "2": modulo_herramientas.menu_herramientas("residente")
                elif op == "3": modulo_prestamos.solicitar_prestamo(u)
                elif op == "0": break
    except ValueError:
        print("Error: Ingrese un ID numérico."); pausar()

if __name__ == "__main__":
    while True:
        login()
        if input("\n¿Desea apagar el sistema? (s/n): ").lower() == 's':
            print("Saliendo..."); break