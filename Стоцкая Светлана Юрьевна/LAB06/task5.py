#!/usr/bin/env python3

import argparse
import re

DIGIT_CHOICE = "digits"
PHONE_NUMBER = "phones"
DOMAIN = "domains"
RESOURCE_ADDRESS = "urls"
DIGIT_PATTERN = r"[0-9]*"
PHONE_PATTERN = r"\+7[0-9]{10}|\+7-\([0-9]{3}\)-[0-9]{3}-[0-9]{2}-[0-9]{2}|[0-9]{2}-[0-9]{2}-[0-9]{2}|[0-9]{6}"
DOMAIN_PATTERN = r"[a-zA-Z0-9-.]+\.[a-zA-Z]{2,}|[а-яА-Я0-9-.]+\.[а-яА-Я]{2,}"
URL_PATTERN = r"(http|https):\/\/[a-zA-Z0-9-.]+\.[a-zA-Z]{2,}[a-zA-Z0-9-._~:\/?#\[\]@!$&'()*+,;=%]*"

def find_numbers(input_file, output_file, choice):
    """
    Ищет во входном файле числа, телефонные номера, доменные имена или url в зависимости от выбранного режима и записывает их в другой файл.
    :param input_file: Путь до входного файла.
    :param output_file: Путь до файла для записи.
    :param choice: Режим, в котором сейчас работает программа.
    :return: Список найденных значений.
    :raises ValueError: Если введённый режим некорректный или если входного файла не существует.
    """
    if choice not in (DIGIT_CHOICE, PHONE_NUMBER, DOMAIN, RESOURCE_ADDRESS):
        raise ValueError("Такого режима не существует, выберите один из четырёх корректных вариантов!")
    try:
        with open(input_file, "r") as file_1:
            text = file_1.read()
            if choice == DIGIT_CHOICE:
                result = re.findall(DIGIT_PATTERN, text)
            elif choice == PHONE_NUMBER:
                result = re.findall(PHONE_PATTERN, text)
            elif choice == DOMAIN:
                result = re.findall(DOMAIN_PATTERN, text)
            else:
                result = re.findall(URL_PATTERN, text)
            if output_file:
                with open(output_file, "a") as file_2:
                    for value in result:
                        file_2.write(value + "\n")
        result.sort()
        return result
    except FileNotFoundError:
        raise ValueError("Входного файла не существует, для работы программы необходимо указать путь к реальному файлу!")

if "__main__" == __name__:
    parser = argparse.ArgumentParser(prog = "word_finder", description = "Программа, которая ищет в файле числа, телефонные номера, доменные имена или url в зависимости от режима и записывает их в другой файл.", epilog = "Всё было найдено!")
    parser.add_argument("input", type = str, help = "Путь до читаемого файла")
    parser.add_argument("-o", "--output", type = str, default = None, help = "Путь до файла для записи")
    parser.add_argument("numbers", type = str, choices = (DIGIT_CHOICE, PHONE_NUMBER, DOMAIN, RESOURCE_ADDRESS), help = "Режим работы")
    args = parser.parse_args()
    final_choices = find_numbers(args.input, args.output, args.numbers)
    values_count = len(final_choices)
    print(f"Найдено {values_count} значений типа {args.numbers}.")
    if not args.output:
        for thing in final_choices:
            print(thing)
