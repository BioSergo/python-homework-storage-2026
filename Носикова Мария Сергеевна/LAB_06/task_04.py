#!/usr/bin/env python3

import argparse
import re


def compile_valid_regex_pattern(pattern_string):
    """
    Компилирует строку в объект регулярного выражения.

    :param pattern_string: Строка с паттерном регулярного выражения.
    :return: Скомпилированный объект регулярного выражения или None при ошибке.
    """
    try:
        return re.compile(pattern_string)
    except re.error as error:
        print(f"Ошибка: некорректное регулярное выражение '{pattern_string}': {error}")
        return None


def extract_regex_matches_from_file(input_path, compiled_pattern):
    """
    Читает файл и находит все совпадения с регулярным выражением.

    :param input_path: Путь к входному файлу.
    :param compiled_pattern: Скомпилированный объект регулярного выражения.
    :return: Список найденных совпадений.
    """
    try:
        with open(input_path, 'r', encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Ошибка: файл '{input_path}' не найден.")
        return []

    return compiled_pattern.findall(content)


def write_matches_to_output_file(matches, output_path):
    """
    Записывает список совпадений в файл, по одному на строку.

    :param matches: Список найденных совпадений.
    :param output_path: Путь к выходному файлу.
    :raises OSError: При ошибке записи.
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as file:
            for match in matches:
                if isinstance(match, tuple):
                    file.write(match[0] + '\n')
                else:
                    file.write(str(match) + '\n')
    except OSError as error:
        print(f"Ошибка записи в файл '{output_path}': {error}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        prog='task_04',
        description='Поиск совпадений регулярного выражения в текстовом файле.',
        epilog='Если выходной файл не указан, результат выводится в терминал.'
    )

    parser.add_argument('input_file', type=str, help='Путь к входному файлу')
    parser.add_argument('pattern', type=str, help='Паттерн регулярного выражения для поиска')
    parser.add_argument('--output-file', type=str, help='Путь к выходному файлу')

    args = parser.parse_args()

    compiled_pattern = compile_valid_regex_pattern(args.pattern)

    if compiled_pattern is None:
        print("Программа завершена из-за некорректного паттерна.")
    else:
        found_matches = extract_regex_matches_from_file(args.input_file, compiled_pattern)

        if not found_matches:
            print(f"Совпадения с паттерном '{args.pattern}' не найдены.")
        else:
            if args.output_file:
                write_matches_to_output_file(found_matches, args.output_file)
                print(f"Результаты записаны в файл: {args.output_file}")
            else:
                for match in found_matches:
                    print(match)

            print(f"Найдено совпадений: {len(found_matches)}")
