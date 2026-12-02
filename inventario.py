productos = [
    {
        "nombre": "Coca Cola 2.25L",
        "precio": 5200,
        "stock": 18
    },
    {
        "nombre": "Alfajor Guaymallen Blanco Triple",
        "precio": 600,
        "stock": 24
    },
    {
        "nombre": "Galletita Surtido Diversion",
        "precio": 3000,
        "stock": 21
    }
]


def ver_inventario():
    print("\n========== INVENTARIO ==========")

    for producto in productos:
        print(
            f"{producto['nombre']} | "
            f"Precio: ${producto['precio']:.2f} | "
            f"Stock: {producto['stock']} unidades"
        )


def buscar_producto(nombre):
    for producto in productos:
        if nombre.strip().lower() == producto["nombre"].lower():
            return producto

    return None
