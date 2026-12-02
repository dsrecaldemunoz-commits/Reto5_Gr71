
# ---------- Tarea 3 - Escenario 1: Datos ----------
mapa_bme680 = {
    "0x75": {"status": True, "calib_val": 12, "limit": 100},
    "0x71": {"status": True, "calib_val": 55, "limit": 200},
    "0x26": {"status": False, "calib_val": 88, "limit": 90}
}

# ---------- Tarea 4 - Escenario 2: Datos ----------
temperaturas_caldera = [110.5, 112.3, 115.8, 111.2, 118.4] * 2000


# ---------- Tarea 3 - Escenario 1 ----------
def tarea3_escenario1():
    MAX_CONSULTAS = 5
    contador = 0

    print("--- SISTEMA DE CONSULTA SENSOR DE CALIDAD DE AIRE INDUSTRIAL ---")

    while contador < MAX_CONSULTAS:
        direccion = input("\nIngrese dirección hexadecimal a consultar: 0x75, 0x71, 0x26 (o escriba 'salir'): ").strip()

        if direccion.lower() == "salir":
            print("Saliendo del sistema...")
            break

        # Consulta del registro (antes era la función consultar_registro)
        datos = mapa_bme680.get(direccion)
        if datos is None:
            print(f"ERROR: '{direccion}' No existe.")
        else:
            print(f"Registro: {direccion}")
            print(f"  Status: {datos.get('status', 'N/D')}")
            print(f"  Valor de calibración: {datos.get('calib_val', 'N/D')}")
            print(f"  Limite: {datos.get('limit', 'N/D')}")

        contador += 1

    print("\nLímite de consultas alcanzado o sesión finalizada.")


# ---------- Tarea 4 - Escenario 2 ----------
def tarea4_escenario2():
    print("--- FILTRADO DE RUIDO TÉRMICO EN CALDERA ---")

    # Filtrado (antes era la función filtrar_ruido_termico)
    temperaturas_filtradas = []
    suma_acumulada = 0
    for i in range(len(temperaturas_caldera)):
        suma_acumulada += temperaturas_caldera[i]
        promedio = suma_acumulada / (i + 1)
        temperaturas_filtradas.append(promedio)

    print(f"Total de lecturas procesadas: {len(temperaturas_filtradas)}")
    print(f"Primeros 5 promedios: {[round(v, 2) for v in temperaturas_filtradas[:5]]}")
    print(f"Último promedio: {temperaturas_filtradas[-1]:.2f}")


# ---------- Main ----------
def main():
    print("\n==============================================")
    print("Daniel Recalde - Tarea 3 - Escenario 1")
    print("==============================================")
    tarea3_escenario1()

    print("\n==============================================")
    print("Daniel Recalde - Tarea 4 - Escenario 2")
    print("==============================================")
    tarea4_escenario2()


if __name__ == "__main__":
    main()