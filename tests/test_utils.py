import unittest
import os
from defrost.utils import log

class TestUtils(unittest.TestCase):

    def test_log_crea_linea_en_archivo(self):
        log_file = "logs/defrost.log"
        mensaje = "Mensaje de prueba para log"

        # Eliminar el archivo si ya existe para prueba limpia
        if os.path.exists(log_file):
            os.remove(log_file)

        log(mensaje)

        self.assertTrue(os.path.exists(log_file))
        with open(log_file, "r") as f:
            contenido = f.read()
            self.assertIn(mensaje, contenido)

if __name__ == '__main__':
    unittest.main()