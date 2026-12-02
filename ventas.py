from inventario import buscar_producto
from validaciones import solicitar_entero


def calcular_venta(precio, cantidad):
    return precio * cantidad


def registrar_venta():

    nombre = input("\nIngrese el nombre del producto: ")

    producto = buscar_producto(nombre)

    if producto is None:
        print("PRODUCTO NO ENCONTRADO")
        return 0

    print("\nPRODUCTO ENCONTRADO")
    print(f"Nombre: {producto['nombre']}")
    print(f"Precio: ${producto['precio']}")
    print(f"Stock disponible: {producto['stock']}")

    cantidad = solicitar_entero(
        "Ingrese la cantidad que desea comprar: ", 1
    )

    if cantidad > producto["stock"]:
        print("STOCK INSUFICIENTE")
        print(f"Solicitó: {cantidad} unidades")
        print(f"Disponibles: {producto['stock']} unidades")
        return 0

    total = calcular_venta(
        producto["precio"], cantidad
    )

    producto["stock"] -= cantidad

    print("\n========== VENTA REGISTRADA ==========")
    print(f"Producto: {producto['nombre']}")
    print(f"Cantidad: {cantidad}")
    print(f"Total: ${total}")
    print(f"Stock restante: {producto['stock']}")

    return total
