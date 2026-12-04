#!/usr/bin/env python3
import argparse
import re

READ_MODE = 'r'
WRITE_MODE = 'w'
EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

def find_emails(text: str) -> list[str]:
    """
    Находит все email-адреса в переданном тексте.

    :param text: исходный текст для поиска
    :return: список найденных email-адресов
    """
    return re.findall(EMAIL_PATTERN, text)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Утилита для поиска email-адресов в файле.")
    parser.add_argument("input_file", type=str, help="Путь к входному файлу")
    parser.add_argument("output_file", type=str, nargs='?', help="Путь к выходному файлу (необязательно)")

    args = parser.parse_args()

    try:
        with open(args.input_file, READ_MODE, encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        parser.error(f"Входной файл '{args.input_file}' не существует.")

    emails = find_emails(content)

    if args.output_file:
        with open(args.output_file, WRITE_MODE, encoding='utf-8') as out_file:
            for email in emails:
                out_file.write(f"{email}\n")
        print(f"Результаты сохранены в файл: {args.output_file}")
    else:
        print("Найденные email-адреса:")
        for email in emails:
            print(email)

    print(f"\nВсего найдено адресов: {len(emails)}")

