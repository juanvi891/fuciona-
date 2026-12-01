from ordenes import registrar_orden, listar_ordenes, actualizar_estado
from reportes import mostrar_resumen
from validaciones import leer_entero

def mostrar_menu():
    print("\\n========== TALLER DE MOTOCICLETAS ==========")
    print("1. Registrar orden de servicio")
    print("2. Consultar órdenes")
    print("3. Actualizar estado")
    print("4. Mostrar resumen")
    print("5. Salir")
 
def ejecutar():
    ordenes = []
    while True:
        mostrar_menu()
        opcion = leer_entero("Seleccione una opción: ")
        if opcion == 1:
            registrar_orden(ordenes)
        elif opcion == 2:
            listar_ordenes(ordenes)
        elif opcion == 3:
            actualizar_estado(ordenes)
        elif opcion == 4:
            mostrar_resumen(ordenes)
        elif opcion == 5:
            print("Sistema finalizado.")
            break
        else:
            print("Opción fuera del menú.")
 
if __name__ == "__main__":
    ejecutar()
