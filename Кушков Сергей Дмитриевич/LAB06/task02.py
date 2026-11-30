#!/usr/bin/env python3

import re
import argparse

INTERRUPTED_ERROR = 2

def find_this(input_file, pattern):
    """
    Читает файл и находит строки с нужным словом.

    :param input_file: Путь к файлу/Название файла
    :param pattern: Искомое слово
    :return: Строки с искомым словом
    """
    word_to_find = fr"\b{pattern}\b"
    objects = []

    with open(input_file, "r", encoding="utf-8") as file:
        search_file = file.readlines()

        for val_str in search_file:
            p = re.compile(word_to_find, re.I)
            search_val = p.search(val_str)

            if search_val:
                objects.append(val_str)

        return objects

if __name__ == "__main__":
    ...
    parser = argparse.ArgumentParser(prog="Поиск соввпадений",
                                     description="Программа для поиска совпадений")

    parser.add_argument("-in", "--input_file", type=str,
                        help="Название файла/путь к файлу")
    parser.add_argument("-to", "--output_file", type=str,
                        help="Выходной файл")
    parser.add_argument("word", type=str, nargs="?",
                        help= "То что нужно найти")

    args = parser.parse_args()

    file_val = args.input_file
    find_word = args.word
    result = find_this(file_val, find_word)
    res_len = len(result)

    try:
        with open(file_val, "r", encoding="utf-8") as f:
            pass
    except FileNotFoundError as err:
        print(f"{err}: Такого файла не существует!")
        exit(INTERRUPTED_ERROR)

    if args.output_file:
        with open(args.output_file, "a", encoding="utf-8") as f:
            f.write(f'Кол-во найденных строк: {res_len}\n')
            for e in result:
                f.write(e + "\n")
    else:
        print(f'Кол-во найденных строк: {res_len}\n')
        for a in result:
            print(a)





