#!/usr/bin/env python3

import argparse

def replace_arf(value):
    """
    Разбирает аргумент для замены в виде OLD=NEW

    :param value: Строка для замены
    :return: Кортеж(old, new) - что и на что поменять
    """
    if '=' not in value:
        raise argparse.ArgumentTypeError(
            f"Ошибка! Аргумент для заметы должен быть в формате old=new, а было получено: {value}"
        )
    parts = value.split('=', 1)
    old, new = parts[0], parts[1]
    return old, new

if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        prog = 'Копировщик файлов',
        description = 'Копирует содержимое файла с возможностью замены текста и добавления изменений',
        epilog = 'Пример: python task5.4.py -i input.txt -o output.txt --replace "кот=собака, --append "Конец"'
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
        required = True,
        help = 'Путь к выходному файлу'
        )
    parser.add_argument(
        '-re', '--replace',
        type = replace_arf,
        default = None,
        help = 'Заменить все старые значения в формате "OLD=NEW'
        )
    parser.add_argument(
        '-a', '--append',
        type = str,
        default = None,
        help = 'Строка для добавления в конец выходного файла'
        )
    parser.add_argument(
        '-f', '--force',
        action = 'store_true',
        help = 'Разрешить перезапись существующего выходного файла'
        )
    args = parser.parse_args()

    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Ошибка!! Входной файл: {args.input} не найден!")
        exit()
    except Exception as e:
        print(f"Ошибка при чтении файла {args.input}: {e}")
        exit()

    try:
        if not args.force:
            with open(args.output, 'x', encoding='utf-8') as f:
                pass
    except FileExistsError:
        print(f"Ошибка! '{args.output}' уже существует! Используйте --force для перезаписи")
        exit()
    except Exception as e:
        print(f"Ошибка при чтении файла {args.input}: {e}")
        exit()

    total_replace = 0

    if args.replace:
        old_str, new_str = args.replace
        total_replace = text.count(old_str)
        text = text.replace(old_str, new_str)

    if args.append:
        if text and not text.endswith('\n'):
            text += '\n'
        text += args.append + '\n'

    try:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(text)
    except Exception as e:
        print(f"Ошибка при записи в файл {args.output}: {e}")
        exit()
    print(f"Файл успешно записан: '{args.input}' -> {args.output}")

    if args.replace:
        print(f"Выполнена замена: {total_replace}")
    if args.append:
        print('Строка добавлена в конец файла')
