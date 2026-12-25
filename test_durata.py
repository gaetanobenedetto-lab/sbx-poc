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

    def test_testo_con_carattere_non_valido(self):
        with self.assertRaises(ValueError):
            in_secondi("1h30x")


if __name__ == "__main__":
    unittest.main()
