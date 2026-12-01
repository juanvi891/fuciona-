def leer_entero(mensaje, minimo=None):
    while True:
        try:
            valor = int(input(mensaje))
            if minimo is not None and valor < minimo:
                print(f"El valor debe ser igual o superior a {minimo}.")
            else:
                return valor
        except ValueError:
            print("Entrada no válida. Digite un número entero.")
 
 
def leer_decimal(mensaje, minimo=0):
    while True:
        try:
            valor = float(input(mensaje).replace(",", "."))
            if valor < minimo:
                print(f"El valor no puede ser inferior a {minimo}.")
            else:
                return valor
        except ValueError:
            print("Entrada no válida. Digite un número.")
 
 
def leer_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este campo no puede quedar vacío.")
