#!/usr/bin/env python3

PROMPT = "Введите числа через пробел: "

if __name__ == '__main__':
    while True:
        user_input = input(PROMPT).strip()
        if not user_input:
            print("Пусто. Не получилось((")
            continue

        try:
            numbers = [int(x) for x in user_input.split()]
            break
        except ValueError:
            print("Ошибка: введите только целые числа.")

    if len(numbers) == len(set(numbers)):
        print("Все числа различны.")
    else:
        print("Есть повторяющиеся числа.")
