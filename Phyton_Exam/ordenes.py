from validaciones import leer_entero, leer_decimal, leer_texto 
 
def registrar_orden(ordenes):
    print("\\n--- REGISTRO DE ORDEN ---")
    numero = leer_texto("Número de orden: ")
    for orden in ordenes:
        if orden["numero"] == numero:
            print("Ese número de orden ya existe.")
            return
 
    cliente = leer_texto("Nombre del cliente: ")
    telefono = leer_texto("Teléfono: ")
    placa = leer_texto("Placa de la moto: ").upper()
    motocicleta = leer_texto("Marca/modelo: ")
    descripcion = leer_texto("Falla o trabajo solicitado: ")
    repuestos = leer_decimal("Costo de repuestos ($): ")
    mano_obra = leer_decimal("Costo de mano de obra ($): ")
    total = repuestos + mano_obra
 
    orden = {
        "numero": numero, "cliente": cliente, "telefono": telefono,
        "placa": placa, "motocicleta": motocicleta,
        "descripcion": descripcion, "repuestos": repuestos,
        "mano_obra": mano_obra, "total": total, "estado": "Recibida"
    }
    ordenes.append(orden)
    print(f"Orden registrada. Valor estimado: ${total:,.2f}")
 
 
def listar_ordenes(ordenes):
    print("\\n--- ÓRDENES DE SERVICIO ---")
    if not ordenes:
        print("No hay órdenes registradas.")
        return
    for orden in ordenes:
        print(f'Orden: {orden["numero"]} | Placa: {orden["placa"]} | '
              f'Cliente: {orden["cliente"]} | Moto: {orden["motocicleta"]} | '
              f'Estado: {orden["estado"]} | Total: ${orden["total"]:,.2f}')

 
 
def actualizar_estado(ordenes):
    print("\\n--- ACTUALIZAR ESTADO ---")
    numero = leer_texto("Número de orden: ")
    for orden in ordenes:
        if orden["numero"] == numero:
            print("1. Recibida")
            print("2. En reparación")
            print("3. Lista para entrega")
            print("4. Entregada")
            opcion = leer_entero("Nuevo estado: ", 1)
            estados = {
                1: "Recibida", 2: "En reparación",
                3: "Lista para entrega", 4: "Entregada"
            }
            if opcion in estados:
                orden["estado"] = estados[opcion]
                print("Estado actualizado.")
            else:
                print("Opción de estado no válida.")
            return
    print("No se encontró la orden.")
