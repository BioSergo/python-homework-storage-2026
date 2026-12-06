#!/usr/bin/env python3

LETTERS = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
ALPHABET = {letter: i + 1 for i, letter in enumerate(LETTERS)}
SHIFR = {i + 1: letter for i, letter in enumerate(LETTERS)}


def encode_text(text):
    """
    шифрует текст: буквы заменяются на числа
    :param text: исходный текст
    :return: строка чисел, разделённых пробелом, слова через _
    """
    result = []
    for word in text.lower().split():
        clean_word = word.strip(".,!?;:")
        if clean_word:
            for symbol in clean_word:
                if symbol in ALPHABET:
                    result.append(str(ALPHABET[symbol]))
            result.append("_")
    if result and result[-1] == "_":
        result.pop()
    return ' '.join(result)


def decode_text(text):
    """
    расшифровывает текст: числа заменяются на буквы
    :param text: строка чисел и разделителей
    :return: расшифрованный текст
    """
    result = []
    for token in text.split():
        if token.isdigit():
            number = int(token)
            result.append(SHIFR.get(number, token))
        elif token == "_":
            result.append(" ")
        else:
            result.append(token)
    return ' '.join(result)


if __name__ == '__main__':
    print("1 зашифровать (буквы в числа)")
    print("2 расшифровать (числа в буквы)")
    mode = input("Ваш выбор: ")

    if mode == '1':
        text = input("Введите текст (без цифр!): ")
        print("Результат:", encode_text(text))
    elif mode == '2':
        text = input("Введите числа через пробел: ")
        print("Результат:", decode_text(text))
    else:
        print("Неверный выбор режима")
