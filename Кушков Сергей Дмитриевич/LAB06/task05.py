#!/usr/bin/env python3

import re
import argparse

INTERRUPTED_ERROR = 2
NEXT_STR = "\n"
POSSIBLE_CHOICES = ("digits", "phones", "domains", "urls")

PATTERNS = {
    "digits": r"\d+(?:[.,]\d+)?",
    "phones": r"(?:\+7(?:\d{10}|-\(\d{3}\)-\d{3}-\d{2}-\d{2})|\d{2}(?:-\d{2}){2}|\b\d{6}\b)",
    "domains": r"(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}",
    "urls": r"https?://(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}(?:/[\w./?%&=-]*)?",
}

LABELS = {
    "digits": "Числа",
    "phones": "Телефонные номера",
    "domains": "Доменные имена",
    "urls": "Ссылки",
}


def find_this(input_file, user_selection):
    """
    Читает файл и находит совпадения по выбранным режимам.

    :param input_file: Содержимое файла
    :param user_selection: Список режимов поиска
    :return: Словарь {режим: [список совпадений]}
    """
    results = {}

    for user_mode in user_selection:
        p = re.compile(PATTERNS[user_mode], re.I)
        matches = []
        for match in p.finditer(input_file):
            found_text = match.group()
            matches.append(found_text)

        results[user_mode] = matches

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
                        choices=POSSIBLE_CHOICES,
                        help="Что хотите найти: digits, phones, domains, urls")

    args = parser.parse_args()
    file_val = args.input_file
    selected_modes = args.modes

    try:
        with open(file_val, "r", encoding="utf-8") as file:
            file_content = file.read()
            result = find_this(file_content, selected_modes)

    except FileNotFoundError as err:
        print(f"{err}: Такого файла не существует!")
        exit(INTERRUPTED_ERROR)

    except OSError as err:
        print(f"Ошибка при чтении файла: {err}")
        exit(INTERRUPTED_ERROR)

    output_lines = []
    for mode in selected_modes:
        output_lines.append(f"---- {LABELS[mode]} ----\n")
        for item in result[mode]:
            output_lines.append(item)
        output_lines.append("")

    output_lines.append("---- Всего совпадений ----\n")
    for mode in selected_modes:
        output_lines.append(f"Кол-во найденных совпадений: {len(result[mode])}")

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





