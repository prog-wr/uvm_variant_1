"""Тесты ассемблера."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from assembler import assemble, parse_program  # noqa: E402


class ParseTest(unittest.TestCase):
    """Проверка промежуточного представления."""

    def test_specification(self):
        """Поля совпадают с тестами из спецификации."""
        lines = ["load,735", "read,793", "write,184", "neg,59"]
        expected = [(6, 735), (4, 793), (1, 184), (5, 59)]
        result = [(c["A"], c["B"]) for c in parse_program(lines)]
        self.assertEqual(result, expected)

    def test_errors(self):
        """Неверные строки отклоняются."""
        for line in ["jump,1", "load", "load,x", "load,1024", "read,-1"]:
            with self.subTest(line=line), self.assertRaises(ValueError):
                parse_program([line])

    def test_machine_code(self):
        """Байты совпадают с тестами из спецификации."""
        lines = ["load,735", "read,793", "write,184", "neg,59"]
        expected = bytes([0xFE, 0x16, 0x00, 0xCC, 0x18, 0x00,
                          0xC1, 0x05, 0x00, 0xDD, 0x01, 0x00])
        self.assertEqual(assemble(parse_program(lines)), expected)


if __name__ == "__main__":
    unittest.main()
