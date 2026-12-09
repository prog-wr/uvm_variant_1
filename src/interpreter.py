"""Интерпретатор УВМ (вариант 1): выполнение программы и дамп памяти."""

import argparse
import json
import sys

MEMORY_SIZE = 1 << 15
COMMAND_SIZE = 3
OPCODE_BITS = 3
OPCODE_MASK = (1 << OPCODE_BITS) - 1
LOAD, READ, WRITE, NEG = 6, 4, 1, 5


def decode_command(chunk):
    """Преобразовать 3 байта в команду с полями A и B."""
    word = int.from_bytes(chunk, "little")
    return {"A": word & OPCODE_MASK, "B": word >> OPCODE_BITS}


class Machine:
    """Состояние УВМ: память данных и регистр-аккумулятор."""

    def __init__(self):
        """Создать машину с обнулённой памятью."""
        self.memory = [0] * MEMORY_SIZE
        self.accumulator = 0

    def execute(self, command):
        """Выполнить одну команду."""
        opcode, operand = command["A"], command["B"]
        if opcode == LOAD:
            self.accumulator = operand
        elif opcode == READ:
            self.accumulator = self.memory[operand]
        elif opcode == WRITE:
            self.memory[operand] = self.accumulator
        elif opcode == NEG:
            self.negate(operand)
        else:
            raise ValueError(f"неподдерживаемый код операции {opcode}")

    def negate(self, target):
        """Записать в target минус значение по адресу из аккумулятора."""
        source = self.accumulator
        if not 0 <= source < MEMORY_SIZE:
            raise ValueError(f"неверный адрес в аккумуляторе: {source}")
        self.memory[target] = -self.memory[source]

    def run(self, code):
        """Выполнить программу из отдельной памяти команд."""
        if len(code) % COMMAND_SIZE:
            raise ValueError("размер программы не кратен 3 байтам")
        for start in range(0, len(code), COMMAND_SIZE):
            self.execute(decode_command(code[start:start + COMMAND_SIZE]))

    def dump(self, first, last):
        """Вернуть содержимое памяти с адреса first по last включительно."""
        if not 0 <= first <= last < MEMORY_SIZE:
            raise ValueError("неверный диапазон адресов")
        return {str(i): self.memory[i] for i in range(first, last + 1)}


def main(argv=None):
    """Запустить интерпретатор из командной строки."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")
    parser.add_argument("program", help="двоичный файл программы")
    parser.add_argument("dump", help="JSON-файл для дампа памяти")
    parser.add_argument("first", type=int, help="первый адрес дампа")
    parser.add_argument("last", type=int, help="последний адрес дампа")
    args = parser.parse_args(argv)
    machine = Machine()
    try:
        with open(args.program, "rb") as file:
            machine.run(file.read())
        memory = machine.dump(args.first, args.last)
        with open(args.dump, "w", encoding="utf-8") as file:
            json.dump(memory, file, indent=2)
    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    print(f"Дамп памяти сохранён: {args.dump}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
