#!/usr/bin/env python3

ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
SPACE_CODE = "0"
MODE_TO_NUM = "1"
MODE_TO_TEXT = "2"


def text_to_numbers(text):
    result = []
    for char in text.lower():
        if char == " ":
            result.append(SPACE_CODE)
        elif char in ALPHABET:
            code = str(ALPHABET.index(char) + 1)
            result.append(code)
    return " ".join(result)


def numbers_to_text(numbers_str):
    parts = numbers_str.split()
    result = ""
    for part in parts:
        if part == SPACE_CODE:
            result += " "
        elif part.isdigit():
            index = int(part) - 1
            if 0 <= index < len(ALPHABET):
                result += ALPHABET[index]
            else:
                result += "?"
        else:
            result += "?"
    return result


if __name__ == "__main__":

    print(f"{MODE_TO_NUM} - Зашифровать текст в числа")
    print(f"{MODE_TO_TEXT} - Расшифровать числа в текст")

    choice = input("Ваш выбор:\n").strip()

    if choice == MODE_TO_NUM:
        user_text = input("Введите текст на русском языке:\n")
        encoded = text_to_numbers(user_text)
        print(f"Зашифрованная последовательность: {encoded}")

    elif choice == MODE_TO_TEXT:
        user_nums = input("Введите числа через пробел (0 для пробела):\n")
        decoded = numbers_to_text(user_nums)
        print(f"Расшифрованный текст: {decoded}")

    else:
        print("Неверный выбор режима")


