#!/usr/bin/env python3

import re
import argparse

INTERRUPTED_ERROR = 2
NEXT_STR = "\n"

PATTERNS = {
    "digits": r"\b\d+(?:[.,]\d+)?\b",
    "phones": r"(?:\+7\d{10}|\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}|\b\d{2}-\d{2}-\d{2}\b|\b\d{6}\b)",
    "domains": r"\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b",
    "urls": r"https?://[^\s\"'<>]+",
}

LABELS = {
    "digits": "Числа",
    "phones": "Телефонные номера",
    "domains": "Доменные имена",
    "urls": "Ссылки",
}


def find_this(input_file, selected_modes):
    """
    Читает файл и находит совпадения по выбранным режимам.

    :param input_file: Название файла
    :param selected_modes: Список режимов поиска
    :return: Словарь {режим: [список совпадений]}
    """
    results = {}

    with open(input_file, "r", encoding="utf-8") as file:
        content = file.read()

        for mode in selected_modes:
            p = re.compile(PATTERNS[mode])
            matches = []
            for match in p.finditer(content):
                found_text = match.group(0)
                matches.append(found_text)

            results[mode] = matches

    return results


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        prog="Поиск по паттерну",
        description="Программа для поиска чисел, телефонов, доменов и ссылок",
    )

    parser.add_argument("input_file", type=str,
                        help="Название файла/путь к файлу")
    parser.add_argument("-out", "--output_file", type=str,
                        help="Выходной файл")
    parser.add_argument("modes", nargs="+",
                        choices=["digits", "phones", "domains", "urls"],
                        help="Режимы поиска: digits, phones, domains, urls")

    args = parser.parse_args()

    file_val = args.input_file

    selected_modes = args.modes

    try:
        result = find_this(file_val, selected_modes)
    except FileNotFoundError as err:
        print(f"{err}: Такого файла не существует!")
        exit(INTERRUPTED_ERROR)
    except OSError as err:
        print(f"Ошибка при чтении файла: {err}")
        exit(INTERRUPTED_ERROR)

    output_lines = []
    for mode in selected_modes:
        output_lines.append(f">>>{LABELS[mode]} ({mode})")
        for item in result[mode]:
            output_lines.append(item)
        output_lines.append("")

    output_lines.append("--- Длина ---")
    for mode in selected_modes:
        output_lines.append(f"{LABELS[mode]}: {len(result[mode])}")

    final_text = NEXT_STR.join(output_lines) + NEXT_STR

    if args.output_file:
        try:
            with open(args.output_file, "w", encoding="utf-8") as f:
                f.write(final_text)
        except OSError as err:
            print(f"Ошибка при записи в выходной файл: {err}")
            exit(INTERRUPTED_ERROR)
    else:
        print(final_text, end="")





