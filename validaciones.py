def solicitar_entero(mensaje, minimo=None):
    while True:
        try:
            numero = int(input(mensaje))

            if minimo is not None and numero < minimo:
                print(f"El valor debe ser mayor o igual a {minimo}.")
                continue

            return numero

        except ValueError:
            print("Error: debe ingresar un numero entero válido.")