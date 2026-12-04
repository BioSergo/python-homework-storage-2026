#!/usr/bin/env python3
import argparse
import re

READ_MODE = 'r'
WRITE_MODE = 'w'

def find_lines_with_word(lines: list[str], target_word: str) -> list[str]:
    """
    Находит все строки, в которых встречается указанное слово (без учета регистра).

    :param lines: список строк для поиска
    :param target_word: искомое слово
    :return: список строк, содержащих слово
    """
    result = []
    pattern = rf"(?i)\b{target_word}\b"

    for line in lines:
        if re.search(pattern, line):
            result.append(line.strip())

    return result

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Поиск строк с указанным словом.")
    parser.add_argument("word", type=str, help="Слово для поиска")
    parser.add_argument("--input", type=str, help="Входной файл")
    parser.add_argument("--output", type=str, help="Выходной файл")

    args = parser.parse_args()

    if not args.input:
        parser.error("Необходимо указать входной файл через аргумент --input.")

    try:
        with open(args.input, READ_MODE, encoding='utf-8') as file:
            file_lines = file.readlines()
    except FileNotFoundError:
        parser.error(f"Входной файл '{args.input}' не найден.")

    matched_lines = find_lines_with_word(file_lines, args.word)

    if args.output:
        with open(args.output, WRITE_MODE, encoding='utf-8') as out_file:
            for line in matched_lines:
                out_file.write(f"{line}\n")
        print(f"Строки сохранены в '{args.output}'.")
    else:
        print(f"Строки, содержащие слово '{args.word}':")
        for line in matched_lines:
            print(line)

    print(f"\nВсего найдено строк: {len(matched_lines)}")

