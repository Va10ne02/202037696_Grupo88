# ESCENARIO 5: Gestión de voltaje en banco de baterías de 24 V - Nodo UNAD
# Sensor: INA219 (TI) - Código refactorizado y documentado
import time


# ---------- Modulo 1: restricciones fisicas (datasheet / especificacion) ----------
V_CORTE_BAJA = 21.0  # V - por debajo: desconexion de carga no prioritaria
V_FLOTACION_MAX = 27.5  # V - limite superior de flotacion segura
V_CRITICO = 30.0  # V - por encima: apertura fisica del circuito
MAX_MUESTRAS = 12  # limite de ciclos de muestreo (evita bucle infinito)
T_MUESTREO = 0.0  # s entre lecturas (INA219: 532 us por conversion a 12 bits)


# ---------- Modulo 2: lazo de control (depende del Modulo 1) ----------
def lazo_control(voltios):
    chequeo_baterias = True
    muestra = 0
    while chequeo_baterias and muestra < MAX_MUESTRAS:
        muestra += 1
        print(f"[{muestra:02d}] V = {voltios:5.2f} V -> ", end="")
        if voltios > V_CRITICO:
            print("PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < V_CORTE_BAJA:
            print("Protección: Desconexión de carga por descarga")
            voltios += 1.0
        elif voltios <= V_FLOTACION_MAX:
            print("Protección: Sistema operativo en flotación")
            voltios += 0.2
        else:
            print("Protección: Disipador térmico activado")
            voltios -= 1.5
        voltios = round(voltios, 2)
        time.sleep(T_MUESTREO)
    motivo = "parada por seguridad" if not chequeo_baterias else "limite de muestras"
    print(f"Fin del lazo: {muestra} muestras ({motivo}).\n")


# ---------- Modulo 3: programa principal (depende del Modulo 2) ----------


if __name__ == "__main__":
    print("=== Prueba 1: banco descargado (19.8 V) ===")
    lazo_control(19.8)
    print("=== Prueba 2: carga cerca del limite (26.9 V) ===")
    lazo_control(26.9)
    print("=== Prueba 3: sobretension (30.4 V) ===")
    lazo_control(30.4)
