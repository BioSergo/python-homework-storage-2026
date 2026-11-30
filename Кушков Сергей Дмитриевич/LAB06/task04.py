#!/usr/bin/env python3

import re
import argparse

INTERRUPTED_ERROR = 2

def find_this(input_file, pattern_var):
    """
    Читает файл и находит совпадения по переданному пааттерну.

    :param input_file: Название файла
    :param pattern_var: Паттерн
    :return: Список совпадений
    """
    pattern = fr"\b{pattern_var}\b"

    with open(input_file, "r", encoding="utf-8") as file:

        search_pattern = file.read()

        p = re.compile(pattern)
        search_val = p.findall(search_pattern)

        return search_val

if __name__ == "__main__":

    parser = argparse.ArgumentParser(prog="Поиск по паттерну",
                                     description="Программа для поиска совпадений")

    parser.add_argument("input_file", type=str,
                        help="Название файла/путь к файлу")
    parser.add_argument("-out", "--output_file", type=str,
                        help="Выходной файл")
    parser.add_argument("repattern", type=str,
                        help= "Паттерн на ваше усмотрение")

    args = parser.parse_args()

    file_val = args.input_file
    user_pattern = args.repattern

    try:
        with open(file_val, "r", encoding="utf-8") as f:
            pass
    except FileNotFoundError as err:
        print(f"{err}: Такого файла не существует!")
        exit(INTERRUPTED_ERROR)

    try:
        check_pattern = fr"\b{re.escape(user_pattern)}"
        pattern_comp = re.compile(check_pattern)
    except re.PatternError:
        print(f"Ваш синтаксис паттерна неправильный, перепроверьте!")
        exit(INTERRUPTED_ERROR)

    result = find_this(file_val, user_pattern)
    res_len = len(result)

    if args.output_file:
        with open(args.output_file, "a", encoding="utf-8") as f:
            f.write(f'Кол-во найденных строк: {res_len}\n')
            for e in result:
                f.write(e + "\n")
    else:
        print(f'Кол-во найденных совпадений: {res_len}\n')
        for a in result:
            print(a)





