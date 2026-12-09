"""Тесты интерпретатора."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from assembler import assemble, parse_program  # noqa: E402
from interpreter import Machine  # noqa: E402


class InterpreterTest(unittest.TestCase):
    """Проверка выполнения программ."""

    def test_negate(self):
        """Унарный минус сохраняет результат в память."""
        path = ROOT / "examples" / "neg.csv"
        with open(path, encoding="utf-8") as file:
            code = assemble(parse_program(file))
        machine = Machine()
        machine.run(code)
        self.assertEqual(machine.memory[200:203], [-5, 0, -1023])
        self.assertEqual(machine.memory[300], 5)

    def test_copy_array(self):
        """Массив копируется на новый адрес."""
        path = ROOT / "examples" / "copy.csv"
        with open(path, encoding="utf-8") as file:
            code = assemble(parse_program(file))
        machine = Machine()
        machine.run(code)
        self.assertEqual(machine.memory[100:105], [11, 22, 33, 44, 55])
        self.assertEqual(machine.memory[200:205], [11, 22, 33, 44, 55])


if __name__ == "__main__":
    unittest.main()
