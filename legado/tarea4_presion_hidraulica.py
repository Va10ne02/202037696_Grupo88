"""Monitoreo de presion hidraulica con umbral de alarma (Escenario 3)."""
UMBRAL_PRESION_ALTA_BAR = 5.0  # Limite fisico de la planta (bar)
historico_presion_bar = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000


def verificar_presion_hidraulica(lectura_bar, historico):
    """Registra la lectura sin copiar el historico y emite la alerta."""
    historico.append(lectura_bar)  # O(1): modifica la lista en sitio
    if lectura_bar > UMBRAL_PRESION_ALTA_BAR:
        estado = "Presion alta"
    else:
        estado = "Presion estable"
    print(estado)
    return estado
