"""Ассемблер УВМ (вариант 1): перевод CSV в машинный код."""

import argparse
import csv
import sys

OPCODES = {"load": 6, "read": 4, "write": 1, "neg": 5}
FIELD_BITS = {"load": 10, "read": 15, "write": 15, "neg": 15}
ROW_LENGTH = 2
OPCODE_BITS = 3
COMMAND_SIZE = 3


def parse_row(row, line):
    """Преобразовать строку CSV в команду с полями A и B."""
    if len(row) != ROW_LENGTH:
        raise ValueError(f"строка {line}: ожидается 'мнемоника,число'")
    name, text = row[0].strip().lower(), row[1].strip()
    if name not in OPCODES:
        raise ValueError(f"строка {line}: неизвестная команда '{name}'")
    try:
        value = int(text, 0)
    except ValueError:
        raise ValueError(f"строка {line}: '{text}' не число") from None
    if not 0 <= value < 1 << FIELD_BITS[name]:
        raise ValueError(f"строка {line}: B={value} вне диапазона")
    return {"A": OPCODES[name], "B": value}


def parse_program(lines):
    """Разобрать программу, пропуская пустые строки и комментарии."""
    program = []
    for line, row in enumerate(csv.reader(lines), start=1):
        if not row or row[0].lstrip().startswith("#"):
            continue
        program.append(parse_row(row, line))
    return program


def encode_command(command):
    """Упаковать поля A и B в 3 байта, младший байт первым."""
    word = command["A"] | command["B"] << OPCODE_BITS
    return word.to_bytes(COMMAND_SIZE, "little")


def assemble(program):
    """Преобразовать список команд в машинный код."""
    return b"".join(encode_command(command) for command in program)


def format_bytes(code):
    """Представить байты в формате тестов из спецификации."""
    return ", ".join(f"0x{byte:02X}" for byte in code)


def main(argv=None):
    """Запустить ассемблер из командной строки."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ")
    parser.add_argument("source", help="исходный CSV-файл")
    parser.add_argument("output", help="двоичный файл-результат")
    parser.add_argument("--test", action="store_true", help="режим теста")
    args = parser.parse_args(argv)
    try:
        with open(args.source, encoding="utf-8", newline="") as file:
            program = parse_program(file)
        code = assemble(program)
        with open(args.output, "wb") as file:
            file.write(code)
    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    print(f"Размер двоичного файла: {len(code)} байт")
    if args.test:
        print(format_bytes(code))
    return 0


if __name__ == "__main__":
    sys.exit(main())

