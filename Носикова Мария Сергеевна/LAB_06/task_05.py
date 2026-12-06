#!/usr/bin/env python3

import argparse
import re


DIGITS_PATTERN = r'\b\d+\b'

PHONES_PATTERN = r'\+7\d{10}|\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}|\b\d{2}-\d{2}-\d{2}\b|\b\d{6}\b'

DOMAINS_PATTERN = r'\b[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?)*\.[a-zA-Z]{2,}\b'

URLS_PATTERN = r'https?://\S+'

PATTERNS = {
    'digits': DIGITS_PATTERN,
    'phones': PHONES_PATTERN,
    'domains': DOMAINS_PATTERN,
    'urls': URLS_PATTERN
}


def compile_patterns_for_modes(modes):
    """
    Компилирует регулярные выражения для заданных режимов поиска.

    :param modes: Список режимов поиска.
    :return: Словарь {режим: скомпилированный паттерн}.
    """
    return {mode: re.compile(PATTERNS[mode]) for mode in modes}


def extract_matches_from_file(input_path, compiled_patterns):
    """
    Читает файл и находит совпадения для каждого режима.

    :param input_path: Путь к входному файлу.
    :param compiled_patterns: Словарь {режим: скомпилированный паттерн}.
    :return: Словарь {режим: список совпадений}.
    """
    try:
        with open(input_path, 'r', encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Ошибка: файл '{input_path}' не найден.")
        return {}

    return {mode: pattern.findall(content) for mode, pattern in compiled_patterns.items()}


def write_results_to_output_file(results, output_path):
    """
    Записывает результаты поиска в файл с разделением по секциям.

    :param results: Словарь {режим: список совпадений}.
    :param output_path: Путь к выходному файлу.
    :raises OSError: При ошибке записи.
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as file:
            for mode, matches in results.items():
                file.write(f'=== {mode.upper()} ===\n')
                for match in matches:
                    file.write(match + '\n')
                file.write(f'Найдено {mode}: {len(matches)}\n\n')
    except OSError as error:
        print(f"Ошибка записи в файл '{output_path}': {error}")


def display_results_in_terminal(results):
    """
    Выводит результаты поиска в терминал с разделением по секциям.

    :param results: Словарь {режим: список совпадений}.
    """
    for mode, matches in results.items():
        print(f'=== {mode.upper()} ===')
        for match in matches:
            print(match)
        print(f'Найдено {mode}: {len(matches)}')
        print()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        prog='task_05',
        description='Поиск чисел, телефонов, доменов и URL в текстовом файле.',
        epilog='Если выходной файл не указан, результат выводится в терминал.'
    )

    parser.add_argument('input_file', type=str, help='Путь к входному файлу')
    parser.add_argument('modes', nargs='+', type=str, choices=['digits', 'phones', 'domains', 'urls'], help='Один или несколько режимов поиска')
    parser.add_argument('--output-file', type=str, help='Путь к выходному файлу')

    args = parser.parse_args()

    compiled_patterns = compile_patterns_for_modes(args.modes)
    results = extract_matches_from_file(args.input_file, compiled_patterns)

    if not results:
        print("Программа завершена из-за ошибки чтения файла.")
    else:
        has_any_matches = any(len(matches) > 0 for matches in results.values())

        if not has_any_matches:
            print(f"Совпадения не найдены ни в одном из режимов: {', '.join(args.modes)}.")
        else:
            if args.output_file:
                write_results_to_output_file(results, args.output_file)
                print(f"Результаты записаны в файл: {args.output_file}")
                for mode, matches in results.items():
                    print(f"Найдено {mode}: {len(matches)}")
            else:
                display_results_in_terminal(results)
