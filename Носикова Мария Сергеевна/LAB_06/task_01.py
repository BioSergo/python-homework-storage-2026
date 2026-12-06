#!/usr/bin/env python3

import argparse
import re

EMAIL_PATTERN = r'[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'


def extract_emails_from_file(input_path):
    """
    Читает файл и извлекает все email-адреса.

    :param input_path: Путь к входному файлу.
    :return: Список найденных email-адресов.
    """
    try:
        with open(input_path, 'r', encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Ошибка: файл '{input_path}' не найден.")
        return []

    pattern = re.compile(EMAIL_PATTERN)
    return pattern.findall(content)


def write_emails_to_output_file(emails, output_path):
    """
    Записывает список email-адресов в файл.

    :param emails: Список email-адресов.
    :param output_path: Путь к выходному файлу.
    :raises OSError: При ошибке записи.
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as file:
            for email in emails:
                file.write(email + '\n')
    except OSError as error:
        print(f"Ошибка записи в файл '{output_path}': {error}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        prog='task_01',
        description='Извлечение email-адресов из текстового файла.',
        epilog='Если выходной файл не указан, результат выводится в терминал.'
    )

    parser.add_argument('input_file', type=str, help='Путь к входному файлу')
    parser.add_argument('--output-file', type=str, help='Путь к выходному файлу')

    args = parser.parse_args()

    found_emails = extract_emails_from_file(args.input_file)

    if not found_emails:
        print("Email-адреса не найдены.")
    else:
        if args.output_file:
            write_emails_to_output_file(found_emails, args.output_file)
            print(f"Результаты записаны в файл: {args.output_file}")
        else:
            for email in found_emails:
                print(email)

        print(f"Найдено email-адресов: {len(found_emails)}")
