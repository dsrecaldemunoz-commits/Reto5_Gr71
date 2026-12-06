# ==================================================
# PROYECTO GRUPAL - TAREA 5
# TAREA 2 - ESCENARIO 4
# CONTROL DE CAUDAL DE BIOETANOL
# ==================================================

def controlar_caudal():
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
# TAREA 3 - DICCIONARIO ANIDADO
# REGISTROS DEL SENSOR MPU6050
# ==================================================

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


def consultar_registro(direccion):
    return registro_mpu.get(direccion, "Registro no encontrado")


# ==================================================
# TAREA 4 - ESCENARIO 5
# PROCESAMIENTO OPTIMIZADO DE ÁNGULOS DE ROBOT
# ==================================================

angulos_eje_robot = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo():
    angulos_enteros = []

    for angulo in angulos_eje_robot:
        valor_final = int(angulo)
        angulos_enteros.append(valor_final)

    return angulos_enteros


# ==================================================
# PROGRAMA PRINCIPAL
# ==================================================

def main():
    print("\n--- TAREA 2: CONTROL DE CAUDAL ---")
    controlar_caudal()

    print("\n--- TAREA 3: REGISTROS MPU6050 ---")
    for direccion, datos in registro_mpu.items():
        print(direccion, datos)

    print("\n--- TAREA 4: ÁNGULOS DEL ROBOT ---")
    resultado = procesar_coordenadas_servo()

    print("Primeros 10 ángulos:", resultado[:10])
    print("Cantidad de ángulos procesados:", len(resultado))


if __name__ == "__main__":
    main()
