#!/usr/bin/env python3

from functools import reduce

MIN_WORD_LENGTH = 7
PROMPT_MESSAGE = "Введите слова через пробел: "


def process_words(words: list) -> None:
    """
    Обрабатывает список слов с помощью filter, map и reduce

    :param words: список строк (слов) для обработки
    :return: None
    """
    filtered = list(filter(lambda w: len(w) >= MIN_WORD_LENGTH, words))
    print(f"После filter: {filtered}")

    if not filtered:
        print("Нет слов, подходящих под условие.")
        return

    words_info = list(map(lambda w: {"word": w, "length": len(w)}, filtered))
    print(f"После map: {words_info}")

    longest = reduce(
        lambda a, b: a if a["length"] >= b["length"] else b,
        words_info,
    )
    print(f"Самое длинное слово: '{longest['word']}' ({longest['length']} букв)")

    total_letters = reduce(lambda acc, info: acc + info["length"], words_info, 0)
    print(f"Суммарное количество букв: {total_letters}")


if __name__ == "__main__":
    raw_str = input(PROMPT_MESSAGE).strip()

    if not raw_str:
        print("Пусто. Не получилось((")
    else:
        words = raw_str.split()
        print(f"Исходный список: {words}")
        process_words(words)
        
