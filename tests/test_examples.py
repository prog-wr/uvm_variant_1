"""Тесты программ этапа 5."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from assembler import assemble, parse_program  # noqa: E402
from interpreter import Machine  # noqa: E402

CASES = {
    "vector.csv": {100: [-1, -5, -10, 0, -100, -512, -1023]},
    "example1.csv": {100: [2, 4, 8, 16, 32], 200: [-2, -4, -8, -16, -32]},
    "example2.csv": {100: [-7, -77, -777], 200: [7, 77, 777]},
    "example3.csv": {100: [-1, -2, -3, -4, -5, -6]},
}


class ExamplesTest(unittest.TestCase):
    """Проверка памяти после выполнения примеров."""

    def test_examples(self):
        """Память соответствует требованиям задач."""
        for name, regions in CASES.items():
            with open(ROOT / "examples" / name, encoding="utf-8") as file:
                code = assemble(parse_program(file))
            machine = Machine()
            machine.run(code)
            for start, expected in regions.items():
                with self.subTest(name=name, start=start):
                    actual = machine.memory[start:start + len(expected)]
                    self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
