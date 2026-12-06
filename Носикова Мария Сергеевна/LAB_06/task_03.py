#!/usr/bin/env python3

import argparse
import datetime
import re


DATE_PATTERN = r'\d{4}-\d{2}-\d{2}'


def validate_date_format(date_string):
    """
    Проверяет, соответствует ли строка формату даты YYYY-MM-DD и является ли она валидной.

    Используется одна конструкция try/except для обеих проверок:
    1. re.fullmatch() проверяет формат строки
    2. datetime.strptime() проверяет, что дата реально существует

    :param date_string: Строка с датой.
    :return: True, если формат и значение валидны.
    """
    try:
        if re.fullmatch(DATE_PATTERN, date_string):
            datetime.datetime.strptime(date_string, '%Y-%m-%d')
            return True
    except ValueError:
        print('Не удалось проверить дату.')
    return False


def extract_lines_with_date_from_file(input_path, target_date):
    """
    Читает лог-файл и находит строки, содержащие указанную дату.

    :param input_path: Путь к входному файлу.
    :param target_date: Искомая дата в формате YYYY-MM-DD.
    :return: Список найденных строк.
    """
    try:
        with open(input_path, 'r', encoding='utf-8') as file:
            lines = file.read().splitlines()
    except FileNotFoundError:
        print(f"Ошибка: файл '{input_path}' не найден.")
        return []

    pattern = re.compile(re.escape(target_date))
    matching_lines = [line for line in lines if pattern.search(line)]

    return matching_lines


def write_lines_to_output_file(lines, output_path):
    """
    Записывает список строк в выходной файл.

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
        prog='task_03',
        description='Поиск строк в лог-файле по заданной дате.',
        epilog='Если выходной файл не указан, результат выводится в терминал.'
    )

    parser.add_argument('input_file', type=str, help='Путь к входному лог-файлу')
    parser.add_argument('date', type=str, help='Дата для поиска в формате YYYY-MM-DD')
    parser.add_argument('--output-file', type=str, help='Путь к выходному файлу')

    args = parser.parse_args()

    if not validate_date_format(args.date):
        print(f"Ошибка: дата '{args.date}' указана в неверном формате. Используйте YYYY-MM-DD.")
    else:
        found_lines = extract_lines_with_date_from_file(args.input_file, args.date)

        if not found_lines:
            print(f"Строки с датой '{args.date}' не найдены.")
        else:
            if args.output_file:
                write_lines_to_output_file(found_lines, args.output_file)
                print(f"Результаты записаны в файл: {args.output_file}")
            else:
                for line in found_lines:
                    print(line)

            print(f"Найдено строк: {len(found_lines)}")
