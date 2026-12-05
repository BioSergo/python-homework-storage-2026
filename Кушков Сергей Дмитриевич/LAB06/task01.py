#!/usr/bin/env python3

import re
import argparse

PATTERN = r'\w.+@\w.+\.[a-zA-Z]{2,}'
INTERRUPTED_ERROR = 2

def finder(input_file):
    """
    Находит адреса по паттерну.

    :param input_file: Содержимое файла
    :return: Список адресов
    """

    p = re.compile(PATTERN)
    objects = p.findall(input_file)

    return objects

if __name__ == "__main__":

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
            file_content = f.read()
            if args.find:
                result = finder(file_content)

    except FileNotFoundError as err:
        print(f"{err}: Такого файла не существует!")
        exit(INTERRUPTED_ERROR)

    if args.output_file:
        with open(args.output_file, "a", encoding="utf-8") as f:
            for e in result:
                f.write(e + "\n")
    else:
        for a in result:
            print(a)



