import unittest

from durata import in_secondi


class TestInSecondi(unittest.TestCase):
    def test_solo_minuti(self):
        self.assertEqual(in_secondi("5m"), 300)

    def test_ore_e_minuti(self):
        self.assertEqual(in_secondi("1h30m"), 5400)

    def test_testo_vuoto(self):
        with self.assertRaises(ValueError):
            in_secondi("")

    def test_testo_extra_dopo_durata_valida(self):
        with self.assertRaises(ValueError):
            in_secondi("1h30mextra")


if __name__ == "__main__":
    unittest.main()
