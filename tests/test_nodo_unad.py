"""Pruebas unitarias del sistema integrado del Nodo UNAD."""

import unittest

from nodo_unad.bateria_ina219 import (
    ESTADO_SOBRETENSION,
    clasificar_voltaje,
    simular_lazo_bateria,
)
from nodo_unad.presion_hidraulica import (
    ESTADO_PRESION_ALTA,
    ESTADO_PRESION_ESTABLE,
    verificar_presion_hidraulica,
)
from nodo_unad.registros_bme680 import normalizar_direccion, \
    resolver_consulta


class PruebasBateria(unittest.TestCase):
    """Verifica el orden de las condiciones y la parada segura."""

    def test_sobretension_tiene_prioridad(self):
        estado, _ = clasificar_voltaje(30.4)
        self.assertEqual(estado, ESTADO_SOBRETENSION)

    def test_lazo_termina(self):
        registros, motivo = simular_lazo_bateria(26.9, mostrar=False)
        self.assertLessEqual(len(registros), 12)
        self.assertEqual(motivo, "límite de muestras")


class PruebasBme680(unittest.TestCase):
    """Verifica la consulta segura del mapa de registros."""

    def test_formatos_de_direccion(self):
        for texto in ("0x61", "0X61", "61"):
            self.assertEqual(normalizar_direccion(texto), "0x61")

    def test_consulta_por_nombre_y_error(self):
        self.assertEqual(resolver_consulta("gas_control"), "0x61")
        self.assertIsNone(resolver_consulta("0x99"))


class PruebasPresion(unittest.TestCase):
    """Verifica el umbral de 5,0 bar y el registro en sitio."""

    def test_umbral(self):
        historico = []
        self.assertEqual(
            verificar_presion_hidraulica(5.0, historico, mostrar=False),
            ESTADO_PRESION_ESTABLE)
        self.assertEqual(
            verificar_presion_hidraulica(5.1, historico, mostrar=False),
            ESTADO_PRESION_ALTA)
        self.assertEqual(len(historico), 2)


if __name__ == "__main__":
    unittest.main()
