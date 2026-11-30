#!/usr/bin/env python3

import re
import argparse

PATTERN = r'[\w.+]+@[\w.]+\.[a-zA-Z]{2,}'
INTERRUPTED_ERROR = 2

def finder(input_file):
    """
    Читает файл и находит адреса.

    :param input_file: Путь к файлу/Название файла
    :return: Список адресов
    """

    with open(input_file, "r", encoding="utf-8") as file:
        search_file = file.read()
        p = re.compile(PATTERN)
        objects = p.findall(search_file)

    return objects

if __name__ == "__main__":
    ...
    parser = argparse.ArgumentParser(prog="Поиск электронной почты",
                                     description="Программа для поиска адрсов электронной почты")

    parser.add_argument("input_file", type=str,
                        help="Название файла/путь к файлу")
    parser.add_argument("-to", "--output_file", type=str,
                        help="Выходной файл")
    parser.add_argument("-f", "--find", action="store_true",
                        help="Флаг поиска")
    args = parser.parse_args()

    file_val = args.input_file
    result = []

    try:
        with open(file_val, "r", encoding="utf-8") as f:
            pass
    except FileNotFoundError as err:
        print(f"{err}: Такого файла не существует!")
        exit(INTERRUPTED_ERROR)

    if args.find:
        result = finder(file_val)
        print(result)

    if args.output_file:
        with open(args.output_file, "a", encoding="utf-8") as f:
            for e in result:
                f.write(e + "\n")
    else:
        for a in result:
            print(a)



