#!/usr/bin/env python3
import argparse
import re

READ_MODE = 'r'
WRITE_MODE = 'w'

def find_custom_matches(text: str, regex_pattern: str) -> list[str]:
    """
    Ищет совпадения в тексте по пользовательскому регулярному выражению.

    :param text: текст для поиска
    :param regex_pattern: строка с регулярным выражением
    :return: список всех найденных совпадений
    """
    compiled_pattern = re.compile(regex_pattern)
    return compiled_pattern.findall(text)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Поиск совпадений по пользовательскому паттерну.")
    parser.add_argument("--input", type=str, required=True, help="Входной файл")
    parser.add_argument("--pattern", type=str, required=True, help="Регулярное выражение")
    parser.add_argument("--output", type=str, help="Выходной файл")

    args = parser.parse_args()

    try:
        re.compile(args.pattern)
    except re.error:
        parser.error("Передано некорректное регулярное выражение.")

    try:
        with open(args.input, READ_MODE, encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        parser.error(f"Не удалось найти файл '{args.input}'.")

    matches = find_custom_matches(content, args.pattern)

    if args.output:
        with open(args.output, WRITE_MODE, encoding='utf-8') as out_file:
            for match in matches:
                out_file.write(f"{match}\n")
        print(f"Совпадения записаны в '{args.output}'.")
    else:
        print("Найденные совпадения:")
        for match in matches:
            print(match)

    print(f"\nВсего найдено совпадений: {len(matches)}")

