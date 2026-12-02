from inventario import ver_inventario, buscar_producto
from ventas import registrar_venta
from recaudacion import registrar_recaudacion, mostrar_recaudacion
from validaciones import solicitar_entero


while True:

    print("\n================================")
    print("           KIOSCO JR")
    print("       SISTEMA DE GESTION")
    print("================================")
    print("1 - Ver inventario")
    print("2 - Buscar producto")
    print("3 - Registrar venta")
    print("4 - Ver recaudacion")
    print("0 - Salir")
    print("================================")

    opcion = solicitar_entero("Seleccione una opcion: ", 0)

    if opcion == 1:
        ver_inventario()

    elif opcion == 2:
        nombre = input("\nIngrese el nombre del producto: ")

        producto = buscar_producto(nombre)

        if producto is not None:
            print("\nPRODUCTO ENCONTRADO")
            print(f"Nombre: {producto['nombre']}")
            print(f"Precio: ${producto['precio']}")
            print(f"Stock: {producto['stock']}")
        else:
            print("PRODUCTO NO ENCONTRADO")

    elif opcion == 3:
        venta = registrar_venta()
        registrar_recaudacion(venta)

    elif opcion == 4:
        mostrar_recaudacion()

    elif opcion == 0:
        print("\nGracias por utilizar Kiosco JR.")
        print("Sistema finalizado.")
        break

    else:
        print("OPCION INVALIDA.")