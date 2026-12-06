"""Programa principal del sistema integrado del Nodo UNAD.

Uso:
    python main.py              demostración de los tres módulos
    python main.py --interactivo  consulta manual de registros BME680
"""

import sys

from nodo_unad.bateria_ina219 import simular_lazo_bateria
from nodo_unad.presion_hidraulica import (
    crear_historico_inicial,
    verificar_presion_hidraulica,
)
from nodo_unad.registros_bme680 import (
    consultar_interactivo,
    consultar_registros,
)


def demostrar_bateria():
    """Prueba el lazo con descarga, flotación y sobretensión."""
    print("=== Módulo 1: banco de baterías de 24 V (INA219) ===")
    for voltaje_inicial_v in (19.8, 26.9, 30.4):
        print(f"-- Voltaje inicial: {voltaje_inicial_v} V")
        simular_lazo_bateria(voltaje_inicial_v)


def demostrar_bme680():
    """Consulta registros por dirección, por nombre y con errores."""
    print("\n=== Módulo 2: mapa de registros del BME680 ===")
    consultar_registros(["0x61", "filter_config", "62", "0x99", "zz"])


def demostrar_presion():
    """Procesa lecturas del transductor de presión hidráulica."""
    print("\n=== Módulo 3: presión hidráulica ===")
    historico = crear_historico_inicial()
    for lectura_bar in (3.2, 4.9, 5.0, 5.4, 6.1):
        verificar_presion_hidraulica(lectura_bar, historico)
    print(f"Muestras en el histórico: {len(historico)}")


def main():
    """Ejecuta la demostración o el modo interactivo."""
    if "--interactivo" in sys.argv:
        consultar_interactivo()
        return
    demostrar_bateria()
    demostrar_bme680()
    demostrar_presion()


if __name__ == "__main__":
    main()
