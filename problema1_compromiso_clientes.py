def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones):
    print("=" * 55)
    print("   INFORME DE NIVEL DE COMPROMISO DE CLIENTES")
    print("=" * 55)
    print(f"{'ID Cliente':<15}{'Duración (s)':<15}{'Clics':<10}{'Compromiso':<15}")
    print("-" * 55)

    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        conteo[nivel] += 1

        print(f"{id_cliente:<15}{duracion:<15}{clics:<10}{nivel:<15}")

    print("-" * 55)
    print("Resumen general:")
    for nivel, cantidad in conteo.items():
        print(f"  - Compromiso {nivel}: {cantidad} sesión(es)")
    print("=" * 55)


def main():
    sesiones_clientes = [
        ["CLI-001", 240, 12],
        ["CLI-002", 45, 5],
        ["CLI-003", 150, 6],
        ["CLI-004", 210, 2],
        ["CLI-005", 195, 10],
        ["CLI-006", 120, 4],
    ]

    generar_informe(sesiones_clientes)


if __name__ == "__main__":
    main()
