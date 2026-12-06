#!/usr/bin/env python3

import argparse
import re

def find_words(input_file, output_file, word):
    """
    Находит во входном файле все вхождения данного слова и записывает строки с ним в другой файл.
    :param input_file: Путь до входного файла.
    :param output_file: Путь до файла для записи.
    :param word: Слово, введённое пользователем.
    :return: Список строк с данным словом.
    :raises ValueError: Если входного файла не существует.
    """
    line_storage = []
    temp_pattern = rf"\b{re.escape(word)}\b"
    pattern = re.compile(temp_pattern)
    try:
        with open(input_file, "r") as file_1:
            for line in file_1.readlines():
                re.search(pattern, line, flags = re.IGNORECASE)
                if re.search(pattern, line):
                    if output_file:
                        with open(output_file, "a") as file_2:
                            file_2.write(line + "\n")
                    else:
                        line_storage.append(line)
        return line_storage
    except FileNotFoundError:
        raise ValueError("Входного файла не существует, для работы программы необходимо указать путь к реальному файлу!")

if "__main__" == __name__:
    parser = argparse.ArgumentParser(prog = "word_finder", description = "Программа, которая ищет в фвйле вхождения данного слова и зпаписывает их в другой файл.", epilog = "Всё найдено!")
    parser.add_argument("word", type = str, help = "Слово, которое ищет программа")
    parser.add_argument("-i", "--input", type = str, help = "Путь до читаемого файла")
    parser.add_argument("-o", "--output", type = str, default = None, help = "Путь до файла для записи")
    args = parser.parse_args()
    lines = find_words(args.input, args.output, args.word)
    line_count = len(lines)
    print(f"Количество строк со словом {args.word}: {line_count}")
    if not args.output:
        for smth in lines:
            print(smth)
