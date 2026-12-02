total_diaria = 0.0


def registrar_recaudacion(importe):
    global total_diaria

    total_diaria += importe


def mostrar_recaudacion():
    print("\n========== RECAUDACION ==========")
    print(f"Total recaudado: ${total_diaria:.2f}")
