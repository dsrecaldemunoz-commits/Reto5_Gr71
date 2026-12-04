
"""
RETO 5 - GRUPO 71
Lenguajes Interpretados - UNAD

Script grupal: cada escenario es una función independiente
y todas se ejecutan desde main().

Integrantes y escenarios:
- Daniel Recalde: Tarea 3 - Escenario 1 (BME680) y Tarea 4 - Escenario 2 (caldera)
- Neyder Moreno: Tarea 2 - Escenario 4 (bioetanol), Tarea 3 (MPU6050)
  y Tarea 4 - Escenario 5 (robot)
"""

# ==================================================
# DATOS - DANIEL RECALDE
# ==================================================

# Tarea 3 - Escenario 1: registros del sensor BME680
mapa_bme680 = {
    "0x75": {"status": True, "calib_val": 12, "limit": 100},
    "0x71": {"status": True, "calib_val": 55, "limit": 200},
    "0x26": {"status": False, "calib_val": 88, "limit": 90}
}

# Tarea 4 - Escenario 2: temperaturas de la caldera
temperaturas_caldera = [110.5, 112.3, 115.8, 111.2, 118.4] * 2000


# ==================================================
# DATOS - NEYDER MORENO
# ==================================================

# Tarea 3: registros del sensor MPU6050
registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x00,
        "sampling_rate": 100
    }
}

# Tarea 4 - Escenario 5: ángulos de los ejes del robot
angulos_eje_robot = [45.5, 90.2, 12.3, 179.9] * 4000


# ==================================================
# TAREA 2 - ESCENARIO 4 (Neyder Moreno)
# Control de caudal de bioetanol
# ==================================================

def tarea2_escenario4():
    caudal = 10.0

    for ciclo in range(50):
        if caudal > 25:
            print("VALIDACIÓN: Lote descartado por turbulencia")
            break

        elif caudal < 12:
            print("Ajuste: Abriendo electroválvula de entrada")
            caudal += 1.5

        elif 12 <= caudal <= 18:
            print("Ajuste: Caudal de destilación en zona óptima")
            caudal += 0.1

        else:
            print("Ajuste: Cerrando compuerta por exceso de flujo")
            caudal -= 2.0

    print("Caudal final:", caudal)


# ==================================================
# TAREA 3 - ESCENARIO 1 (Daniel Recalde)
# Consulta segura de registros del sensor BME680
# ==================================================

def tarea3_escenario1():
    MAX_CONSULTAS = 5
    contador = 0

    print("--- SISTEMA DE CONSULTA SENSOR DE CALIDAD DE AIRE INDUSTRIAL ---")

    while contador < MAX_CONSULTAS:
        direccion = input(
            "\nIngrese dirección hexadecimal a consultar: "
            "0x75, 0x71, 0x26 (o escriba 'salir'): "
        ).strip()

        if direccion.lower() == "salir":
            print("Saliendo del sistema...")
            break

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


# ==================================================
# TAREA 3 - REGISTROS MPU6050 (Neyder Moreno)
# Diccionario anidado del sensor MPU6050
# ==================================================

def tarea3_mpu6050():
    for direccion, datos in registro_mpu.items():
        print(direccion, datos)


# ==================================================
# TAREA 4 - ESCENARIO 2 (Daniel Recalde)
# Filtrado de ruido térmico en caldera
# ==================================================

def tarea4_escenario2():
    print("--- FILTRADO DE RUIDO TÉRMICO EN CALDERA ---")

    temperaturas_filtradas = []
    suma_acumulada = 0
    for i in range(len(temperaturas_caldera)):
        suma_acumulada += temperaturas_caldera[i]
        promedio = suma_acumulada / (i + 1)
        temperaturas_filtradas.append(promedio)

    print(f"Total de lecturas procesadas: {len(temperaturas_filtradas)}")
    print(f"Primeros 5 promedios: {[round(v, 2) for v in temperaturas_filtradas[:5]]}")
    print(f"Último promedio: {temperaturas_filtradas[-1]:.2f}")


# ==================================================
# TAREA 4 - ESCENARIO 5 (Neyder Moreno)
# Procesamiento optimizado de ángulos de robot
# ==================================================

def tarea4_escenario5():
    angulos_enteros = []

    for angulo in angulos_eje_robot:
        valor_final = int(angulo)
        angulos_enteros.append(valor_final)

    print("Primeros 10 ángulos:", angulos_enteros[:10])
    print("Cantidad de ángulos procesados:", len(angulos_enteros))


# ==================================================
# PROGRAMA PRINCIPAL
# ==================================================

def main():
    print("\n==============================================")
    print("Neyder Moreno - Tarea 2 - Escenario 4: Control de caudal")
    print("==============================================")
    tarea2_escenario4()

    print("\n==============================================")
    print("Daniel Recalde - Tarea 3 - Escenario 1: Sensor BME680")
    print("==============================================")
    tarea3_escenario1()

    print("\n==============================================")
    print("Neyder Moreno - Tarea 3: Registros MPU6050")
    print("==============================================")
    tarea3_mpu6050()

    print("\n==============================================")
    print("Daniel Recalde - Tarea 4 - Escenario 2: Ruido térmico")
    print("==============================================")
    tarea4_escenario2()

    print("\n==============================================")
    print("Neyder Moreno - Tarea 4 - Escenario 5: Ángulos del robot")
    print("==============================================")
    tarea4_escenario5()


if __name__ == "__main__":
    main()
