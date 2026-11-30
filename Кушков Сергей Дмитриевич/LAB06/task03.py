#!/usr/bin/env python3

import re
import argparse

ISO_8601_DATE_FORMAT = r'\b\d{4}\b-\b\d{2}\b-\b[0-9]{2}\b'
INTERRUPTED_ERROR = 2

def find_this(input_file, date):
    """
    Функция, которая читает файл и находит строки содержащие нужную дату.

    :param input_file: Название файла/Путь к файлу
    :param date: Искомая дата
    :return: Строки с совпадением
    """
    date_to_find = fr"\b{date}\b"
    objects = []

    with open(input_file, "r", encoding="utf-8") as file:

        search_date = file.readlines()

        for val_str in search_date:
            p = re.compile(date_to_find)
            search_val = p.search(val_str)

            if search_val:
                objects.append(val_str)

        return objects

if __name__ == "__main__":
    ...
    parser = argparse.ArgumentParser(prog="Поиск логов по дате",
                                     description="Программа для поиска совпадений")

    parser.add_argument("input_file", type=str,
                        help="Название файла/путь к файлу")
    parser.add_argument("-to", "--output_file", type=str,
                        help="Выходной файл")
    parser.add_argument("date", type=str, nargs="?",
                        help= "По чему искать")

    args = parser.parse_args()

    file_val = args.input_file
    find_date = args.date


    try:
        with open(file_val, "r", encoding="utf-8") as f:
            pass
    except FileNotFoundError as err:
        print(f"{err}: Такого файла не существует!")
        exit(INTERRUPTED_ERROR)

    try:
        if not re.fullmatch(ISO_8601_DATE_FORMAT, find_date):
            raise ValueError
    except ValueError as err:
        print(f"{err}: Дата не соответствует формату: YYYY-MM-DD")
        exit(INTERRUPTED_ERROR)

    result = find_this(file_val, find_date)
    res_len = len(result)

    if args.output_file:
        with open(args.output_file, "a", encoding="utf-8") as f:
            f.write(f'Кол-во найденных строк: {res_len}\n')
            for e in result:
                f.write(e + "\n")
    else:
        print(f'Кол-во найденных строк: {res_len}\n')
        for a in result:
            print(a)





