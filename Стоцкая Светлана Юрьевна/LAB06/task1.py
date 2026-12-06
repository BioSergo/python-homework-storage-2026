#!/usr/bin/env python3

import argparse
import re

PATTERN = r"[a-zA-Z0-9.]+@[a-zA-Z0-9.]+\.[a-zA-Z0-9]{2,}"

def find_emails(input_file, output_file):
    """
    Ищет во входном файле все email-адреса с помощью регулярного выражения и записывает их в выходной файл.
    :param input_file: Путь до входного файла.
    :param output_file: Путь до файла для записи.
    :return: Список найденных email-адресов.
    :raises ValueError: Если входного файла не существует.
    """
    try:
        with open(input_file, "r") as file_1:
            text = file_1.read()
            result = re.findall(PATTERN, text)
            if output_file:
                with open(output_file, "a") as file_2:
                    for email in result:
                        file_2.write(email + "\n")
        return result
    except FileNotFoundError:
        raise ValueError("Входного файла не существует, для работы программы необходимо указать путь к реальному файлу!")

if "__main__" == __name__:
    parser = argparse.ArgumentParser(prog = "emails_script", description = "Программа для поиска в файле email-адресов и записи их в другой файл.", epilog = "Все email-адреса нашли!")
    parser.add_argument("input", type = str, help = "Путь до читаемого файла")
    parser.add_argument("-o", "--output", type = str, default = None, help = "Путь до файла для записи")
    args = parser.parse_args()
    emails = find_emails(args.input, args.output)
    emails_count = len(emails)
    print(f"Количество найденных email-адресов: {emails_count}")
    for line in emails:
        print(line)
