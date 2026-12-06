#!/usr/bin/env python3

import argparse
import re

GENERAL_PATTERN = r"[0-9]{4}-[0-9]{2}-[0-9]{2}"

def find_dates(input_file, output_file, some_date):
    """
    Находит во входном файле все строки, содержащие указанную дату и записывает их в другой файл.
    :param input_file: Путь до входного файла.
    :param output_file: Путь до файла для записи.
    :param some_date: Данная пользователем дата YYYY-MM-DD.
    :return: Список найденных строк с данной датой.
    :raises ValueError: Если дата была подана не в формате YYYY-MM-DD или если входного файла не существует.
    """
    if re.fullmatch(GENERAL_PATTERN, some_date):
        line_storage = []
        temp_pattern = rf"\b{re.escape(some_date)}\b"
        date_pattern = re.compile(temp_pattern)
    else:
        raise ValueError("Дата была подана не в формате YYYY-MM-DD, это нужно исправить!")
    try:
        with open(input_file, "r") as file_1:
            for line in file_1.readlines():
                re.search(date_pattern, line)
                if re.search(date_pattern, line):
                    if output_file:
                        with open(output_file, "a") as file_2:
                            file_2.write(line + "\n")
                    else:
                        line_storage.append(line)
        return line_storage
    except FileNotFoundError:
        raise ValueError("Входного файла не существует, для работы программы необходимо указать путь к реальному файлу!")

if "__main__" == __name__:
    parser = argparse.ArgumentParser(prog = "word_finder", description = "Программа, которая ищет в файле все строки с указанной датой и записывает их в другой файл.", epilog = "Все строки с нужной датой найдены!")
    parser.add_argument("input", type = str, help = "Путь до читаемого файла")
    parser.add_argument("-o", "--output", type = str, default = None, help = "Путь до файла для записи")
    parser.add_argument("date", type = str, help = "Дата в формате YYYY-MM-DD")
    args = parser.parse_args()
    lines = find_dates(args.input, args.output, args.date)
    line_count = len(lines)
    print(f"Количество строк с датой {args.date}: {line_count}")
    if not args.output:
        for smth in lines:
            print(smth)
