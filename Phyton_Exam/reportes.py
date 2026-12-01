def mostrar_resumen(ordenes):
    print("\\n--- RESUMEN DEL TALLER ---")
    total_ordenes = len(ordenes)
    valor_acumulado = sum(o["total"] for o in ordenes)
    estados = {
        "Recibida": 0, "En reparación": 0,
        "Lista para entrega": 0, "Entregada": 0
    }
    for orden in ordenes:
        estados[orden["estado"]] += 1
 
    print(f"Órdenes registradas: {total_ordenes}")
    print(f"Valor estimado acumulado: ${valor_acumulado:,.2f}")
    for estado, cantidad in estados.items():
        print(f"{estado}: {cantidad}")
 
    if total_ordenes > 0:
        print(f"Valor promedio por orden: ${valor_acumulado / total_ordenes:,.2f}")
    else:
        print("Aún no hay órdenes para calcular el promedio.")
