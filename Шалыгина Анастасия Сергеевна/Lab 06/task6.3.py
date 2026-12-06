#!/usr/bin/env python3

import argparse
import re

MIN_MONTH = 1
MAX_MONTH = 12
MIN_DAY = 1
MAX_DAY = 31
MIN_YEAR = 0
DATE_PATTERN = re.compile(r'(\d{4})-(\d{2})-(\d{2})')

def is_valid_date(data_string):
    """
    Проверяет, является ли строка корректной датой в формате YYYY-MM-DD

    :param data_string: Строка с датой для проверки
    :return: True, если дата корректна, иначе False
    """
    matches = DATE_PATTERN.fullmatch(data_string)
    if matches is None:
        return False
    year = int(matches.group(1))
    month = int(matches.group(2))
    day = int(matches.group(3))

    if not (MIN_MONTH<= month <= MAX_MONTH):
        return False
    if not(MIN_DAY<= day <= MAX_DAY):
        return False
    if year < MIN_YEAR:
        return False

    return True

def find_lines_with_data(text, search_date):
    """
    Находит все строки текста, содержащие указанную дату

    :param text: Исходный текст для поиска
    :param search_date: Дата в формате YYYY-MM-DD
    :return: Список строк, в которых найдена дата
    """
    pattern = re.compile(rf"\b{re.escape(search_date)}\b")
    return [current_line for current_line in text.splitlines() if pattern.search(current_line)]

if __name__ == '__main__':

    parser = argparse.ArgumentParser(
        prog = 'Поиск даты в файле',
        description= 'Программа для поиска строк с указанной датой в файле',
        epilog='Пример: python task6.3.py 2026-09-25 -i input.txt -o result.txt'
    )

    parser.add_argument(
        'date',
        type = str,
        help = 'Дата для поиска в формате YYYY-MM-DD'
    )

    parser.add_argument(
        '-i', '--input',
        type = str,
        required = True,
        help = 'Путь к входному файлу'
    )

    parser.add_argument(
        '-o', '--output',
        type = str,
        help = 'Путь к выходному файлу для сохранения результата (если не указан - вывод в терминал)'
    )

    args = parser.parse_args()

    if not is_valid_date(args.date):
        print(f"Ошибка! Дата '{args.date}' указана в неверном формате!! Используйте формат YYYY-MM-DD")
        exit()

    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Ошибка!! Входной файл {args.input} не найден!!")
        exit()
    except Exception as e:
        print(f"Ошибка при чтении файла '{args.input}': {e}")
        exit()

    found_lines = find_lines_with_data(content, args.date)

    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                for line in found_lines:
                    f.write(line + '\n')
            print(f"Найдено строк: {len(found_lines)}")
            print(f"Результат сохранен в файл: {args.output}")
        except Exception as e:
            print(f"Ошибка при записи в файл '{args.output}': {e}")
            exit()

    else:
        print(f"Найдено строк: {len(found_lines)}")
        if found_lines:
            print('\n Список строк:')
            for line in found_lines:
                print(line)
