#!/usr/bin/env python3

VOWELS = "аеёиоуыэюяaeiouy"
CONSONANTS = "бвгджзйклмнпрстфхцчшщbcdfghjklmnpqrstvwxz"
PUNCTUATION = r".,!?;:-()\"'"


def analyze_text(text):
    words_tuple = tuple(text.split())

    clean_words = []
    for word in words_tuple:
        cleaned = word.lower().strip(PUNCTUATION)

        if cleaned != "":
             clean_words.append(cleaned)

    set_clean_words = set(clean_words)
    unique_words_count = len(set_clean_words)

    vowels_count = 0
    consonants_count = 0
    punctuation_count = 0

    for char in text.lower():
        if char in VOWELS:
            vowels_count += 1
        elif char in CONSONANTS:
            consonants_count += 1
        elif char in PUNCTUATION:
            punctuation_count += 1

    result = {
          "words_tuple": words_tuple,
          "unique_count": unique_words_count,
          "vowels_count": vowels_count,
          "consonants_count": consonants_count,
          "punctuation_count": punctuation_count,
      }

    return result

if __name__ == "__main__":
    user_text = input("Введите строку слов через пробел:\n")
    stats = analyze_text(user_text)

    words, unique, vowels, consonants, punct = stats.values()

    print(f"Кортеж слов: {words}")
    print(f"Количество уникальных слов: {unique}")
    print(f"Гласных букв: {vowels}")
    print(f"Согласных букв: {consonants}")
    print(f"Знаков препинания: {punct}")



