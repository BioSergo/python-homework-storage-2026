#!/usr/bin/env python3

import argparse
import re

def find_pattern(input_file, output_file, pattern):
    """
    Ищет во входном файле все совпадения с регулярным выражением и записывает их в другой файл.
    :param input_file: Путь до входного файла.
    :param output_file: Путь до файла для записи.
    :param pattern: Паттерн регулярного выражения.
    :return: Список совпадений с регулярным выражением.
    :raises ValueError: Если паттерн содержит синтаксические ошибки или если входного файла не существует.
    """
    try:
        temp_pattern = rf"\b{re.escape(pattern)}\b"
        final_pattern = re.compile(temp_pattern)
    except re.error:
        raise ValueError("Введённый паттерн содержит синтаксические ошибки и не может корректно использоваться!")
    try:
        with open(input_file, "r") as file_1:
            text = file_1.read()
            result = re.findall(final_pattern, text)
            if output_file:
                with open(output_file, "a") as file_2:
                    for phrase in result:
                        file_2.write(phrase + "\n")
            return result
    except FileNotFoundError:
         raise ValueError("Входного файла не существует, для работы программы необходимо указать путь к реальному файлу!")

if "__main__" == __name__:
    parser = argparse.ArgumentParser(prog = "word_finder", description = "Программа, которая ищет в файле совпадения с данным регулярным выражением и записывает их в другой файл", epilog = "Все совпадения найдены!")
    parser.add_argument("input", type = str, help = "Путь до читаемого файла")
    parser.add_argument("-o", "--output", type = str, default = None, help = "Путь до файла для записи")
    parser.add_argument("pattern", type = str, help = "Паттерн регулярного выражения")
    args = parser.parse_args()
    phrases = find_pattern(args.input, args.output, args.pattern)
    phrases_count = len(phrases)
    print(f"Количество найденных совпадений: {phrases_count}")
    if not args.output:
        for smth in phrases:
            print(smth)
