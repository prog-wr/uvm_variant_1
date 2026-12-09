"""Тесты разбора программы."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from assembler import parse_program  # noqa: E402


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


if __name__ == "__main__":
    unittest.main()
