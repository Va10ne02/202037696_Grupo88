"""Medición de tiempo de CPU y memoria del módulo de presión (Tarea 4).

Compara el algoritmo original, que copia el histórico en cada lectura
(O(N)), con el optimizado, que agrega la lectura en sitio (O(1)).
Parámetros: 1000 lecturas, promedio de 10 corridas, perf_counter().
"""

import random
import sys
import time
import tracemalloc
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nodo_unad.presion_hidraulica import (  # noqa: E402
    crear_historico_inicial,
    verificar_presion_hidraulica,
)
from nodo_unad.parametros import UMBRAL_PRESION_ALTA_BAR  # noqa: E402

NUM_LECTURAS = 1000
NUM_CORRIDAS = 10


def verificar_con_copia(lectura_bar, estado_sistema):
    """Versión original: duplica el histórico completo en cada lectura."""
    copia_memoria = estado_sistema["historico"].copy()
    copia_memoria.append(lectura_bar)
    if lectura_bar > UMBRAL_PRESION_ALTA_BAR:
        estado = "Presión alta"
    else:
        estado = "Presión estable"
    estado_sistema["historico"] = copia_memoria
    return estado


def medir_original(lecturas):
    """Devuelve el tiempo en segundos del algoritmo con copia."""
    estado_sistema = {"historico": crear_historico_inicial()}
    inicio = time.perf_counter()
    for lectura_bar in lecturas:
        verificar_con_copia(lectura_bar, estado_sistema)
    return time.perf_counter() - inicio


def medir_optimizado(lecturas):
    """Devuelve el tiempo en segundos del algoritmo en sitio."""
    historico = crear_historico_inicial()
    inicio = time.perf_counter()
    for lectura_bar in lecturas:
        verificar_presion_hidraulica(lectura_bar, historico, mostrar=False)
    return time.perf_counter() - inicio


def pico_memoria_kb(funcion, lecturas):
    """Devuelve el pico de memoria (KB) de una corrida."""
    tracemalloc.start()
    funcion(lecturas)
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return pico / 1024


def main():
    """Imprime la comparación de rendimiento."""
    random.seed(202037696)
    lecturas = [round(random.uniform(0.5, 7.0), 2)
                for _ in range(NUM_LECTURAS)]
    t_original = sum(medir_original(lecturas)
                     for _ in range(NUM_CORRIDAS)) / NUM_CORRIDAS
    t_optimizado = sum(medir_optimizado(lecturas)
                       for _ in range(NUM_CORRIDAS)) / NUM_CORRIDAS
    reduccion = (1 - t_optimizado / t_original) * 100
    print(f"Original  : {t_original * 1000:8.2f} ms / {NUM_LECTURAS}"
          " lecturas")
    print(f"Optimizado: {t_optimizado * 1000:8.2f} ms / {NUM_LECTURAS}"
          " lecturas")
    print(f"Reducción : {reduccion:6.2f} % "
          f"({t_original / t_optimizado:.0f} veces)")
    print(f"Pico RAM original  : "
          f"{pico_memoria_kb(medir_original, lecturas):7.1f} KB")
    print(f"Pico RAM optimizado: "
          f"{pico_memoria_kb(medir_optimizado, lecturas):7.1f} KB")


if __name__ == "__main__":
    main()
