#!/usr/bin/env python3
import argparse
import re
from enum import Enum

class SearchMode(Enum):
    """
    Перечисление доступных режимов поиска данных в тексте.
    """
    DIGITS = "digits"
    PHONES = "phones"
    DOMAINS = "domains"
    URLS = "urls"

READ_MODE = 'r'
WRITE_MODE = 'w'

PATTERN_DIGITS = r'\d+'
PATTERN_PHONES = r'\+7\d{10}|\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}|\d{2}-\d{2}-\d{2}|\d{6}'
PATTERN_DOMAINS = r'[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
PATTERN_URLS = r'https?://[a-zA-Z0-9./?-]+'

def extract_data(text: str, modes: list[str]) -> dict[str, list[str]]:
    """
    Извлекает данные из текста в зависимости от выбранных режимов.

    :param text: исходный текст
    :param modes: список запрашиваемых режимов поиска
    :return: словарь, где ключ - режим, а значение - список найденных совпадений
    """
    results = {}

    if SearchMode.DIGITS.value in modes:
        results[SearchMode.DIGITS.value] = re.findall(PATTERN_DIGITS, text)

    if SearchMode.PHONES.value in modes:
        results[SearchMode.PHONES.value] = re.findall(PATTERN_PHONES, text)

    if SearchMode.DOMAINS.value in modes:
        results[SearchMode.DOMAINS.value] = re.findall(PATTERN_DOMAINS, text)

    if SearchMode.URLS.value in modes:
        results[SearchMode.URLS.value] = re.findall(PATTERN_URLS, text)

    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Сборщик различных данных из текста.")
    parser.add_argument("--input", type=str, required=True, help="Входной файл")

    allowed_choices = [mode.value for mode in SearchMode]
    parser.add_argument("--mode", type=str, nargs='+', choices=allowed_choices, required=True, help="Режимы поиска")

    parser.add_argument("--output", type=str, help="Выходной файл")

    args = parser.parse_args()

    try:
        with open(args.input, READ_MODE, encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        parser.error(f"Входной файл '{args.input}' не существует.")

    extracted = extract_data(content, args.mode)

    output_lines = []
    summary_lines = ["\n--- Статистика ---"]

    for mode_name, items in extracted.items():
        output_lines.append(f"=== {mode_name.upper()} ===")
        for item in items:
            output_lines.append(item)
        output_lines.append("")

        summary_lines.append(f"Найдено {mode_name}: {len(items)}")

    final_text = "\n".join(output_lines)
    summary_text = "\n".join(summary_lines)

    if args.output:
        with open(args.output, WRITE_MODE, encoding='utf-8') as out_file:
            out_file.write(final_text)
        print(f"Данные сохранены в '{args.output}'.")
        print(summary_text)
    else:
        print(final_text)
        print(summary_text)

