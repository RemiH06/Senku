import random
import unittest
from types import SimpleNamespace as N

from commands import COMANDOS, ejecutar_comando


def mensaje(menciones=()):
    return N(author=N(display_name="Remi"), mentions=[N(display_name=m) for m in menciones])


class Comandos(unittest.TestCase):
    def test_todos_contestan(self):
        for nombre in COMANDOS:
            self.assertTrue(ejecutar_comando(nombre, "", mensaje()), nombre)

    def test_lista_y_alias(self):
        for nombre in ("comandos", "commands", "help", "ayuda"):
            self.assertIn("!senku", ejecutar_comando(nombre, "", mensaje()))
        # El saludo sale al azar: con la misma semilla, el alias tiene que dar lo mismo que el comando
        random.seed(7)
        hi = ejecutar_comando("hi", "", mensaje())
        random.seed(7)
        self.assertEqual(hi, ejecutar_comando("hola", "", mensaje()))

    def test_desconocido(self):
        self.assertIsNone(ejecutar_comando("nada", "", mensaje()))

    def test_dado(self):
        for _ in range(50):
            n = int(ejecutar_comando("dado", "4", mensaje()).split("**")[1])
            self.assertTrue(1 <= n <= 4)
        self.assertIn("d6", ejecutar_comando("dado", "9999", mensaje()))

    def test_elige(self):
        self.assertIn(ejecutar_comando("elige", "a | b", mensaje()).split()[-1], ("a", "b"))
        self.assertIn("dos opciones", ejecutar_comando("elige", "a", mensaje()))

    def test_abrazo_usa_mencion(self):
        self.assertIn("Ana", ejecutar_comando("abrazo", "<@1>", mensaje(["Ana"])))

    def test_reaccion(self):
        tipo, emojis = ejecutar_comando("aplausos", "", mensaje())
        self.assertEqual(tipo, "reaccion")
        self.assertTrue(emojis)


if __name__ == "__main__":
    unittest.main()
