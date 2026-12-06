#!/usr/bin/env python3

import argparse
import re


def extract_lines_matching_word_from_file(input_path, search_word):
    """
    Читает файл и находит все строки, содержащие указанное слово.

    :param input_path: Путь к входному файлу.
    :param search_word: Слово для поиска.
    :return: Список найденных строк.
    """
    try:
        with open(input_path, 'r', encoding='utf-8') as file:
            lines = file.read().splitlines()
    except FileNotFoundError:
        print(f"Ошибка: файл '{input_path}' не найден.")
        return []

    pattern = re.compile(re.escape(search_word), re.IGNORECASE)
    matching_lines = [line for line in lines if pattern.search(line)]

    return matching_lines


def write_matching_lines_to_output(lines, output_path):
    """
    Записывает список строк в файл.

    :param lines: Список строк для записи.
    :param output_path: Путь к выходному файлу.
    :raises OSError: При ошибке записи.
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as file:
            for line in lines:
                file.write(line + '\n')
    except OSError as error:
        print(f"Ошибка записи в файл '{output_path}': {error}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        prog='task_02',
        description='Поиск строк, содержащих заданное слово, в текстовом файле.',
        epilog='Если выходной файл не указан, результат выводится в терминал.'
    )

    parser.add_argument('word', type=str, help='Слово для поиска')
    parser.add_argument('--input-file', type=str, default='input.txt', help='Путь к входному файлу (по умолчанию input.txt)')
    parser.add_argument('--output-file', type=str, help='Путь к выходному файлу')

    args = parser.parse_args()

    found_lines = extract_lines_matching_word_from_file(args.input_file, args.word)

    if not found_lines:
        print(f"Строки, содержащие слово '{args.word}', не найдены.")
    else:
        if args.output_file:
            write_matching_lines_to_output(found_lines, args.output_file)
            print(f"Результаты записаны в файл: {args.output_file}")
        else:
            for line in found_lines:
                print(line)

        print(f"Найдено строк: {len(found_lines)}")
