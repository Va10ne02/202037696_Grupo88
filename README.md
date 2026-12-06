# 202037696_Grupo88 – Sistema integrado de supervisión del Nodo UNAD

Proyecto final del curso **Lenguajes Interpretados (202037696)**, Tarea 5,
UNAD – ECBTI. Integra en una sola arquitectura de software los módulos
desarrollados durante el periodo:

| Módulo | Origen | Función |
|---|---|---|
| `nodo_unad/bateria_ina219.py` | Tarea 2 | Lazo de protección del banco de baterías de 24 V (sensor INA219) |
| `nodo_unad/registros_bme680.py` | Tarea 3 | Consulta segura del mapa de registros del sensor BME680 (I2C) |
| `nodo_unad/presion_hidraulica.py` | Tarea 4 | Monitoreo de presión hidráulica con alarma de 5,0 bar (algoritmo O(1)) |
| `nodo_unad/parametros.py` | Integración | Umbrales físicos y límites de operación en un solo lugar |

## Estructura

```
202037696_Grupo88/
├── main.py                    # programa principal (demostración)
├── nodo_unad/                 # paquete integrado y normalizado (PEP 8)
├── benchmark/medir_rendimiento.py  # tiempo de CPU y memoria (Tarea 4)
├── tests/test_nodo_unad.py    # pruebas unitarias
├── legado/                    # scripts originales de las Tareas 2, 3 y 4
└── setup.cfg                  # reglas de estilo (79 caracteres)
```

## Ejecución

```bash
python main.py                 # demostración de los tres módulos
python main.py --interactivo   # consulta manual de registros BME680
python -m unittest             # pruebas unitarias
python benchmark/medir_rendimiento.py
```

En Google Colab: `!git clone <url-del-repositorio>`, luego
`%cd 202037696_Grupo88` y `!python main.py`.

## Verificación de estilo PEP 8

```bash
pip install pycodestyle
python -m pycodestyle .        # 0 faltas en el código integrado
python -m pycodestyle legado   # 11 faltas E501 en los scripts originales
```

Reglas comunes: sangría de 4 espacios, `snake_case` para variables y
funciones, `MAYUSCULAS` con unidad para constantes (`_V`, `_BAR`, `_S`),
docstrings en todas las funciones y ninguna línea mayor de 79 caracteres.

## Resultados de rendimiento (Tarea 4, Google Colab)

| Métrica | Original | Optimizado |
|---|---|---|
| Tiempo de CPU (1000 lecturas) | 65,72 ms | 0,85 ms |
| Pico de memoria RAM | 299,7 KB | 149,8 KB |
| Reducción de tiempo | — | 98,70 % (≈ 77 veces) |

## Autoría y roles

Yuly Vanessa Arenas Romero – Líder de integración, Auditora PEP 8,
Redactora técnica y Revisora de calidad (regla de contingencia de roles).
