#!/usr/bin/env python3

PROMPT = "Введите строку слов через пробел: "
VOWELS = "аеёиоуыэюя"
PUNCTUATION = ".,!?;:-()"

if __name__ == '__main__':
    text = input(PROMPT).strip()

    if not text:
        print("Пусто. Не получилось((")
    else:
        words = tuple(text.split())

        vowels = 0
        consonants = 0
        punct = 0

        for char in text.lower():
            if char in VOWELS:
                vowels += 1
            elif char.isalpha():
                consonants += 1
            elif char in PUNCTUATION:
                punct += 1

        print(f"Кортеж слов: {words}")
        print(f"Уникальных слов: {len(set(words))}")
        print(f"Гласных: {vowels}")
        print(f"Согласных: {consonants}")
        print(f"Знаков препинания: {punct}")
