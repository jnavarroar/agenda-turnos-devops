import unittest
from pathlib import Path

# Carpeta principal del proyecto
RAIZ = Path(__file__).resolve().parents[1]
SRC = RAIZ / "src"


class PruebasAgendaTurnos(unittest.TestCase):

    def test_pagina_principal(self):
        contenido = (SRC / "index.html").read_text(
            encoding="utf-8"
        )

        self.assertIn("AgendaTurnos", contenido)
        self.assertIn('id="especialidades"', contenido)
        self.assertIn('id="horarios"', contenido)

    def test_formulario_demostrativo(self):
        contenido = (SRC / "index.html").read_text(
            encoding="utf-8"
        )

        self.assertIn("<form", contenido)
        self.assertIn('id="nombre"', contenido)
        self.assertIn('id="especialidad"', contenido)
        self.assertIn("No se enviará ni almacenará", contenido)

    def test_ruta_verificacion(self):
        contenido = (SRC / "verificacion.html").read_text(
            encoding="utf-8"
        )

        self.assertIn("Servicio disponible", contenido)
        self.assertIn("Verificación correcta", contenido)

    def test_archivos_estaticos(self):
        self.assertTrue((SRC / "index.html").is_file())
        self.assertTrue((SRC / "styles.css").is_file())
        self.assertTrue((SRC / "verificacion.html").is_file())

if __name__ == "__main__":
    unittest.main()
