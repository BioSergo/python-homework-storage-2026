#!/usr/bin/env python3

import argparse
import re

EMAIL_PATTERN = re.compile(
    r"[a-zA-Z0-9._%+-]+"
    r"@"
    r"[a-zA-Z0-9]+"
    r"(?:\.[a-zA-Z0-9]+)*"
    r"\.[a-zA-Z]{2,}"
)

def is_valid_email(email_address):
    """
    Проверяет, является ли строка корректным email-адресом

    :param email_address: Строка для проверки
    :return: True, если адрес корректный, иначе False
    """
    return bool(EMAIL_PATTERN.fullmatch(email_address))

def find_emails(text):
    """
    Находит все email-адреса в тексте

    :param text: Исходный текст для поиска
    :return: Список найденных email-дресов
    """
    return EMAIL_PATTERN.findall(text)


if __name__ == '__main__':

    parser = argparse.ArgumentParser(
        prog = 'Поиск email',
        description = 'Программа для извлечения email-адресов из текстового файла',
        epilog = 'Пример: python task6.1.py -i input.txt -o emails.txt',
    )

    parser.add_argument(
        '-i', '--input',
        type = str,
        required = True,
        help = 'Путь к входному файлу'
    )
    parser.add_argument(
        '-o', '--output',
        type = str,
        help = "Путь к выходному файлу для сохранения email (если не указан - вывод в терминал)"
    )

    args = parser.parse_args()
    try:
        with open(args.input, 'r',  encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Ошибка!!! Входной файл '{args.input}' не найден!!!")
        exit()
    except Exception as e:
        print(f"Ошибка при чтении файла '{args.input}': {e}")
        exit()

    emails = find_emails(content)

    if args.output:
        try:
            with open(args.output, 'w',  encoding='utf-8') as f:
                for email in emails:
                    f.write(email + '\n')
            print(f"Найдено email-адресов: {len(emails)}")
            print(f"Результат сохранен в файл: {args.output}")
        except Exception as e:
            print(f"Ошибка при записи в файл '{args.output}': {e}")
            exit()
    else:
        print(f"Найдено email-адресов: {len(emails)}")
        if emails:
            print('\n Список email:')
            for email in emails:
                print(email)
