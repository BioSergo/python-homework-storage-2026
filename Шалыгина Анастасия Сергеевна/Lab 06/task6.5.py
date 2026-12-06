#!/usr/bin/env python3

import argparse
import re

VALID_MODES = ('digits', 'phones', 'domains', 'urls')
DIGITS_PATTERN = re.compile(r"\d+")
PHONE_PATTERNS = {
    'format_full': re.compile(r"(?<![\d+])\+7\d{10}(?!\d)"),
    'format_bracket': re.compile(r"\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}(?!\d)"),
    'format_city': re.compile(r"(?<![\d-])\d{2}-\d{2}-\d{2}(?![\d-])"),
    'format_short': re.compile(r"(?<!\d)\d{6}(?!\d)")
}
DOMAIN_PATTERNS = re.compile(r"(?<![@\w/:])(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b")
URL_PATTERN = re.compile(r"https?://[a-zA-Z0-9._%/?=&#-]+")

def find_digits(text):
    """
    Находит все последовательности цифр в тексте

    :param text: Исходный текст
    :return: Список найденных чисел
    """

    return DIGITS_PATTERN.findall(text)

def find_phones(text):
    """
    Находит все телефоны в четырёх форматах

    :param text: Исходный текст
    :return: Словарь со списками телефонов по форматам
    """

    return {format_key: format_pattern.findall(text) for format_key, format_pattern in PHONE_PATTERNS.items()}


def find_domains(text):
    """
    Находит все доменные имена в тексте

    :param text: Исходный текст
    :return: Список найденных доменов
    """
    return DOMAIN_PATTERNS.findall(text)

def find_urls(text):
    """
    Находит все URL-ссылки в тексте

    :param text: Исходный текст
    :return: Список найденных ссылок
    """

    return URL_PATTERN.findall(text)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        prog ='Поиск данных в файле',
        description= 'программа для поиска чисел, телефонов, доменов и ссылок в текстовом файле',
        epilog= 'Пример: python task6.5.py phones -i input.txt -o result.txt'
    )

    parser.add_argument(
        'mode',
        type = str,
        choices= VALID_MODES,
        help ='Режим поиска: digits, phones, domain или urls'
    )
    parser.add_argument(
        '-i', '--input',
        type = str,
        required= True,
        help = 'Путь к входному файлу'
    )
    parser.add_argument(
        '-o', '--output',
        type = str,
        help ='Путь к выходному файлу (если не указан - вывод в терминал)'
    )
    args = parser.parse_args()

    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Ошибка! Входной файл '{args.input}' не найден!")
        exit()
    except Exception as e:
        print(f"Ошибка при чтении файла '{args.input}': {e}")
        exit()

    if args.mode == 'digits':
        results = find_digits(content)
    elif args.mode == 'phones':
        results = find_phones(content)
    elif args.mode == 'domains':
        results = find_domains(content)
    elif args.mode == 'urls':
        results = find_urls(content)
    else:
        print(f"Ошибка! Неизвестный режим: {args.mode}")
        exit()

    if isinstance(results, dict):
        total_count = sum(len(v) for v in results.values())
    else:
        total_count = len(results)

    if args.output:
        if isinstance(results, dict):
            flat_result = []
            for values in results.values():
                flat_result.extend(values)
        else:
            flat_result = results

        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                for values in flat_result:
                    f.write(values + '\n')
            print(f"Найдено значений: {total_count}")
            print(f"Результат сохранен в файл: '{args.output}'")
        except Exception as e:
            print(f"Ошибка при записи в файл: '{args.output}': {e}")
            exit()
    else:
        print(f"\nРежим: {args.mode}")
        if isinstance(results, dict):
            format_names = {
                "format_full": "+7XXXXXXXXXX",
                "format_bracket": "+7-(XXX)-XXX-XX-XX",
                "format_city": "XX-XX-XX",
                "format_short": "XXXXXX"
            }
            for key, label in format_names.items():
                count = len(results[key])
                print(f"Формат {label}: найдено {count}")
                for value in results[key]:
                    print(f"{value}")
        else:
            print(f"Найдено значений: {total_count}")
            for value in results:
                print(f"{value}")
        print(f"\nИтого найдено значений: '{total_count}'")
