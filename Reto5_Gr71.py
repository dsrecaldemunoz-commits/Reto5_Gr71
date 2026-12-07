"""
RETO 5 - GRUPO 71
Lenguajes Interpretados - UNAD

Script grupal: cada escenario es una función independiente
y todas se ejecutan desde main().

Integrantes y escenarios:
- Daniel Recalde: Tarea 3 - Escenario 1 (BME680)
  y Tarea 4 - Escenario 2 (caldera)
- Neyder Moreno: Tarea 2 - Escenario 4 (bioetanol), Tarea 3 (MPU6050)
  y Tarea 4 - Escenario 5 (robot)
- Kevin Jair Guerrero Hernández: Tarea 2 - Escenario 5 (baterías INA219),
  Tarea 3 - Escenario 5 (controlador MPPT)
  y Tarea 4 - Escenario 4 (frecuencia en inversores)
"""

import random
import timeit

# ==================================================
# DATOS - DANIEL RECALDE
# ==================================================

# Tarea 3 - Escenario 1: registros del sensor BME680
mapa_bme680 = {
    "0x75": {"status": True, "calib_val": 12, "limit": 100},
    "0x71": {"status": True, "calib_val": 55, "limit": 200},
    "0x26": {"status": False, "calib_val": 88, "limit": 90},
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
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x00,
        "sampling_rate": 100,
    },
}

# Tarea 4 - Escenario 5: ángulos de los ejes del robot
angulos_eje_robot = [45.5, 90.2, 12.3, 179.9] * 4000


# ==================================================
# DATOS - KEVIN JAIR GUERRERO HERNANDEZ
# ==================================================

# Tarea 3 - Escenario 5: registros del controlador de carga solar (MPPT)
sensor_mppt = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}

# Alias para permitir la búsqueda por nombre de registro
alias_registros = {
    "PV_ARRAY": "0x10",
    "BATTERY": "0x11",
    "LOAD_RELAY": "0x15",
}

# Control numérico para evitar bucles infinitos
max_intentos_mppt = 5

# Tarea 4 - Escenario 4: límites de frecuencia y datos de prueba
frecuencia_minima = 59.5
frecuencia_maxima = 60.5
historial_freq = [60.1, 59.9, 60.0, 59.6, 60.4] * 800
historial_prueba = [60.1, 59.9, 61.2, 59.6, 58.8]


# ==================================================
# TAREA 2 - ESCENARIO 4 (Neyder Moreno)
# Control de caudal de bioetanol
# ==================================================

def tarea2_escenario4():
    """Ajusta el caudal de bioetanol durante 50 ciclos."""
    caudal = 10.0

    for _ in range(50):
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
# TAREA 2 - ESCENARIO 5 (Kevin Jair Guerrero Hernández)
# Gestión de voltaje en banco de baterías (sensor INA219)
# ==================================================

def tarea2_escenario5():
    """Simula 15 mediciones de voltaje y aplica las protecciones."""
    muestras = 0
    max_muestras = 15

    while muestras < max_muestras:
        voltios = random.uniform(20.0, 25.5)

        print(f"\nMuestra {muestras + 1}")
        print(f"Voltaje medido por INA219: {voltios:.2f} V")

        if voltios < 21.0:
            print("Protección: Desconexión de carga por descarga.")

        elif voltios <= 25.5:
            print("Protección: Sistema operativo en flotación.")

        else:
            print("Peligro: Sobretensión extrema. Fusible abierto.")

        muestras += 1

    print("\nMonitoreo finalizado.")
    print(f"Total de muestras realizadas: {muestras}")


# ==================================================
# TAREA 3 - ESCENARIO 1 (Daniel Recalde)
# Consulta segura de registros del sensor BME680
# ==================================================

def tarea3_escenario1():
    """Consulta registros del BME680 con limite de consultas."""
    max_consultas = 5
    contador = 0

    print("--- SISTEMA DE CONSULTA SENSOR DE CALIDAD DE AIRE ---")

    while contador < max_consultas:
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
            print(f"  Límite: {datos.get('limit', 'N/D')}")

        contador += 1

    print("\nLímite de consultas alcanzado o sesión finalizada.")


# ==================================================
# TAREA 3 - REGISTROS MPU6050 (Neyder Moreno)
# Diccionario anidado del sensor MPU6050
# ==================================================

def tarea3_mpu6050():
    """Imprime los registros del sensor MPU6050."""
    for direccion, datos in registro_mpu.items():
        print(direccion, datos)


# ==================================================
# TAREA 3 - ESCENARIO 5 (Kevin Jair Guerrero Hernández)
# Controlador de carga solar fotovoltaica (registros MPPT)
# ==================================================

def tarea3_escenario5():
    """Consulta registros MPPT por dirección hexadecimal o por alias."""
    intentos = 0
    print("\nCONSULTA DE REGISTROS - SENSOR MPPT\n")
    print(f"Límite máximo de consultas por sesión: {max_intentos_mppt}\n")

    while intentos < max_intentos_mppt:
        intentos += 1
        print(f"# Consulta [{intentos}/{max_intentos_mppt}]")

        entrada = input(
            "Ingrese dirección (0x10, 0x11, 0x15) o nombre "
            "(PV_ARRAY, BATTERY, LOAD_RELAY) ['SALIR' para terminar]: "
        ).strip()

        if entrada.lower() == "salir":
            print("\n>> Sesión finalizada por el usuario.")
            break

        direccion_hex = None

        if sensor_mppt.get(entrada.lower()):
            direccion_hex = entrada.lower()
        elif sensor_mppt.get(entrada.upper()):
            direccion_hex = entrada.upper()
        elif alias_registros.get(entrada.upper()):
            direccion_hex = alias_registros.get(entrada.upper())

        datos_registro = sensor_mppt.get(direccion_hex)

        if datos_registro:
            origen = datos_registro.get("hardware_source", "N/A")
            limite = datos_registro.get("max_safe_value", "N/A")
            bandera = datos_registro.get("system_flag", "N/A")
            print("\n REGISTRO ENCONTRADO CON ÉXITO:")
            print(f"      Dirección Hexadecimal : {direccion_hex}")
            print(f"      Origen de Hardware    : {origen}")
            print(f"      Límite Máximo Seguro  : {limite}")
            print(f"      Bandera de Sistema    : {bandera}\n")
        else:
            print(f"\nError: El registro '{entrada}' no existe en el mapa.\n")

    if intentos >= max_intentos_mppt:
        print(">> Límite de consultas alcanzado. Sesión cerrada.")


# ==================================================
# TAREA 4 - ESCENARIO 2 (Daniel Recalde)
# Filtrado de ruido térmico en caldera
# ==================================================

def tarea4_escenario2():
    """Calcula el promedio acumulado de las temperaturas de la caldera."""
    print("--- FILTRADO DE RUIDO TÉRMICO EN CALDERA ---")

    temperaturas_filtradas = []
    suma_acumulada = 0
    for i in range(len(temperaturas_caldera)):
        suma_acumulada += temperaturas_caldera[i]
        promedio = suma_acumulada / (i + 1)
        temperaturas_filtradas.append(promedio)

    primeros = [round(valor, 2) for valor in temperaturas_filtradas[:5]]
    print(f"Total de lecturas procesadas: {len(temperaturas_filtradas)}")
    print(f"Primeros 5 promedios: {primeros}")
    print(f"Último promedio: {temperaturas_filtradas[-1]:.2f}")


# ==================================================
# TAREA 4 - ESCENARIO 4 (Kevin Jair Guerrero Hernández)
# Sincronización de frecuencia en inversores solares
# ==================================================

def validar_frecuencia_red(frecuencias_nodo):
    """Valida que las frecuencias estén dentro del rango permitido."""
    for frecuencia_actual in frecuencias_nodo:
        if (frecuencia_actual < frecuencia_minima
                or frecuencia_actual > frecuencia_maxima):
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
            return False

    return True


def tarea4_escenario4():
    """Valida el historial de frecuencias y mide el tiempo de ejecución."""
    print("--- SINCRONIZACIÓN DE FRECUENCIA EN INVERSORES SOLARES ---")

    resultado = validar_frecuencia_red(historial_freq)
    print("Resultado de la validación:", resultado)

    repeticiones = 1000
    tiempo_total = timeit.timeit(
        lambda: validar_frecuencia_red(historial_freq),
        number=repeticiones,
    )
    promedio_ms = tiempo_total / repeticiones * 1000
    print(f"Tiempo promedio por validación: {promedio_ms:.4f} ms")

    resultado = validar_frecuencia_red(historial_prueba)
    print("Resultado de la validación:", resultado)


# ==================================================
# TAREA 4 - ESCENARIO 5 (Neyder Moreno)
# Procesamiento optimizado de ángulos de robot
# ==================================================

def tarea4_escenario5():
    """Convierte a entero los ángulos de los ejes del robot."""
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
    """Ejecuta todos los escenarios, ordenados por tarea."""
    # ---------- TAREA 2 ----------
    print("\n" + "=" * 46)
    print("Neyder Moreno - Tarea 2 - Escenario 4: Control de caudal")
    print("=" * 46)
    tarea2_escenario4()

    print("\n" + "=" * 46)
    print("Kevin Jair Guerrero - Tarea 2 - Escenario 5: Voltaje de baterías")
    print("=" * 46)
    tarea2_escenario5()

    # ---------- TAREA 3 ----------
    print("\n" + "=" * 46)
    print("Daniel Recalde - Tarea 3 - Escenario 1: Sensor BME680")
    print("=" * 46)
    tarea3_escenario1()

    print("\n" + "=" * 46)
    print("Neyder Moreno - Tarea 3: Registros MPU6050")
    print("=" * 46)
    tarea3_mpu6050()

    print("\n" + "=" * 46)
    print("Kevin Jair Guerrero - Tarea 3 - Escenario 5: Controlador MPPT")
    print("=" * 46)
    tarea3_escenario5()

    # ---------- TAREA 4 ----------
    print("\n" + "=" * 46)
    print("Daniel Recalde - Tarea 4 - Escenario 2: Ruido térmico")
    print("=" * 46)
    tarea4_escenario2()

    print("\n" + "=" * 46)
    print("Kevin Jair Guerrero - Tarea 4 - Escenario 4: Frecuencia inversores")
    print("=" * 46)
    tarea4_escenario4()

    print("\n" + "=" * 46)
    print("Neyder Moreno - Tarea 4 - Escenario 5: Ángulos del robot")
    print("=" * 46)
    tarea4_escenario5()


if __name__ == "__main__":
    main()
