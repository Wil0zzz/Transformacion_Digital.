"""Pruebas básicas para el ejercicio del promedio."""
import unittest

from promedio import calcular_promedio


class TestPromedio(unittest.TestCase):
    def test_promedio_general(self):
        self.assertEqual(calcular_promedio([8, 9, 10]), 9.0)

    def test_un_valor(self):
        self.assertEqual(calcular_promedio([7]), 7.0)

    def test_lista_vacia(self):
        with self.assertRaises(ValueError):
            calcular_promedio([])


if __name__ == "__main__":
    unittest.main()
