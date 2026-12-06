"""Lazo de protección del banco de baterías de 24 V (sensor INA219)."""

import time

from nodo_unad.parametros import (
    MAX_MUESTRAS_BATERIA,
    PERIODO_MUESTREO_S,
    UMBRAL_CORTE_BAJA_V,
    UMBRAL_CRITICO_V,
    UMBRAL_FLOTACION_MAX_V,
)

ESTADO_SOBRETENSION = "PELIGRO: sobretensión extrema. Fusible abierto."
ESTADO_DESCARGA = "Protección: desconexión de carga por descarga."
ESTADO_FLOTACION = "Protección: sistema operativo en flotación."
ESTADO_SATURACION = "Protección: disipador térmico activado."


def clasificar_voltaje(voltaje_v):
    """Devuelve el estado de protección y el ajuste simulado del voltaje.

    La condición crítica se evalúa primero para que una sobretensión
    nunca quede oculta por otra rama.
    """
    if voltaje_v > UMBRAL_CRITICO_V:
        return ESTADO_SOBRETENSION, 0.0
    if voltaje_v < UMBRAL_CORTE_BAJA_V:
        return ESTADO_DESCARGA, 1.0
    if voltaje_v <= UMBRAL_FLOTACION_MAX_V:
        return ESTADO_FLOTACION, 0.2
    return ESTADO_SATURACION, -1.5


def simular_lazo_bateria(voltaje_inicial_v,
                         max_muestras=MAX_MUESTRAS_BATERIA,
                         mostrar=True):
    """Ejecuta el lazo de muestreo con parada segura y número finito.

    Retorna la lista de registros (muestra, voltaje_v, estado) y el
    motivo de finalización del lazo.
    """
    voltaje_v = voltaje_inicial_v
    chequeo_baterias = True
    muestra = 0
    registros = []
    while chequeo_baterias and muestra < max_muestras:
        muestra += 1
        estado, ajuste_v = clasificar_voltaje(voltaje_v)
        registros.append((muestra, voltaje_v, estado))
        if mostrar:
            print(f"[{muestra:02d}] V = {voltaje_v:5.2f} V -> {estado}")
        if estado == ESTADO_SOBRETENSION:
            chequeo_baterias = False
        voltaje_v = round(voltaje_v + ajuste_v, 2)
        time.sleep(PERIODO_MUESTREO_S)
    if chequeo_baterias:
        motivo = "límite de muestras"
    else:
        motivo = "parada por seguridad"
    if mostrar:
        print(f"Fin del lazo: {muestra} muestras ({motivo}).")
    return registros, motivo
