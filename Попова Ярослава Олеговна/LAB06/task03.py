#!/usr/bin/env python3
import argparse
import re

READ_MODE = 'r'
WRITE_MODE = 'w'
DATE_VALIDATION_PATTERN = r'^\d{4}-\d{2}-\d{2}$'

def filter_by_date(lines: list[str], target_date: str) -> list[str]:
    """
    Отбирает строки, содержащие указанную дату.

    :param lines: список строк из файла
    :param target_date: дата для поиска
    :return: отфильтрованный список строк
    """
    result = []
    for line in lines:
        if target_date in line:
            result.append(line.strip())
    return result

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Поиск логов по дате.")
    parser.add_argument("--input", type=str, required=True, help="Входной файл")
    parser.add_argument("--date", type=str, required=True, help="Дата в формате YYYY-MM-DD")
    parser.add_argument("--output", type=str, help="Выходной файл")

    args = parser.parse_args()

    if not re.fullmatch(DATE_VALIDATION_PATTERN, args.date):
        parser.error("Дата указана в неверном формате! Используйте YYYY-MM-DD.")

    try:
        with open(args.input, READ_MODE, encoding='utf-8') as file:
            log_lines = file.readlines()
    except FileNotFoundError:
        parser.error(f"Файл '{args.input}' не существует.")

    found_lines = filter_by_date(log_lines, args.date)

    if args.output:
        with open(args.output, WRITE_MODE, encoding='utf-8') as out_file:
            for line in found_lines:
                out_file.write(f"{line}\n")
        print(f"Сохранено в '{args.output}'.")
    else:
        for line in found_lines:
            print(line)

    print(f"\nКоличество найденных строк: {len(found_lines)}")

