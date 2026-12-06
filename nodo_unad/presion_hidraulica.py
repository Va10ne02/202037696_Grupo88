"""Monitoreo de presión hidráulica con alarma por umbral."""

from nodo_unad.parametros import UMBRAL_PRESION_ALTA_BAR

ESTADO_PRESION_ALTA = "Presión alta"
ESTADO_PRESION_ESTABLE = "Presión estable"


def crear_historico_inicial():
    """Devuelve el histórico de referencia de 15 000 lecturas (bar)."""
    return [1.2, 3.4, 5.6, 2.1, 4.5] * 3000


def verificar_presion_hidraulica(lectura_bar, historico, mostrar=True):
    """Registra la lectura sin copiar el histórico y emite la alerta.

    append() modifica la lista en sitio con costo O(1) amortizado.
    """
    historico.append(lectura_bar)
    if lectura_bar > UMBRAL_PRESION_ALTA_BAR:
        estado = ESTADO_PRESION_ALTA
    else:
        estado = ESTADO_PRESION_ESTABLE
    if mostrar:
        print(f"{lectura_bar:4.1f} bar -> {estado}")
    return estado
