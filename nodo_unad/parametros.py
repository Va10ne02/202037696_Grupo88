"""Parámetros físicos y de operación del Nodo UNAD.

Todos los umbrales del sistema se definen en este módulo para que el
operario de planta los ajuste en un solo lugar, sin modificar la lógica
de control. Cada nombre indica la magnitud y su unidad.
"""

# Banco de baterías de 24 V (sensor INA219, Tarea 2)
UMBRAL_CORTE_BAJA_V = 21.0      # desconexión de carga no prioritaria
UMBRAL_FLOTACION_MAX_V = 27.5   # límite superior de flotación segura
UMBRAL_CRITICO_V = 30.0         # apertura física del circuito
MAX_MUESTRAS_BATERIA = 12       # tope del lazo de muestreo
PERIODO_MUESTREO_S = 0.0        # INA219: 532 us por conversión a 12 bits

# Mapa de registros del sensor BME680 (Tarea 3)
MAX_CONSULTAS_BME680 = 5        # tope de consultas por ejecución

# Presión hidráulica (Tarea 4)
UMBRAL_PRESION_ALTA_BAR = 5.0   # límite físico de alarma de la planta
