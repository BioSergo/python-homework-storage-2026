#!/usr/bin/env python3

import argparse
import re


def find_lines_with_word(text, search_word):
    """
    Находит все строки текста, содержащие указанное слово

    :param text: Исходный текст для поиска.
    :param search_word: Слово для поиска.
    :return: Список строк, в которых найдено слово.
    """
    pattern = re.compile(rf"\b{re.escape(search_word)}\b", re.IGNORECASE)
    return [current_line for current_line in text.splitlines() if pattern.search(current_line)]

if __name__ == '__main__':

    parser = argparse.ArgumentParser(
        prog = 'Поиск слова в файле',
        description = 'Программа для поиска вхождений слова в текстовом файле',
        epilog = 'Пример: python task6.2.py кот -i input.txt -o result.txt'
    )

    parser.add_argument(
        'word',
        type = str,
        help = 'Слово для поиска в файле'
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
        help = 'Путь к выходному файлу для сохранения результата (если не указан - вывод в терминал)'
    )

    args = parser.parse_args()

    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Ошибка!! Входной файл: '{args.input}' не был найден!!")
        exit()
    except Exception as e:
        print(f"Ошибка в чтении файла '{args.input}': {e}")
        exit()

    found_lines = find_lines_with_word(content, args.word)

    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                for line in found_lines:
                    f.write(line + '\n')
            print(f"Найдено строк: {len(found_lines)}")
            print(f"Результат сохранен в файл: {args.output}")
        except Exception as e:
            print(f"Ошибка при записи в файл '{args.output}': {e}")
            exit()
    else:
        print(f"Найдено строк: {len(found_lines)}")
        if found_lines:
            print('\nСписок строк:')
            for line in found_lines:
                print(line)
