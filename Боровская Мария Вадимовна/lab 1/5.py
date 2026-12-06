#!/usr/bin/env python3

import math


def read_positive(prompt):
    """
    запрашивает положительное число
    :param prompt: приглашение для ввода
    :return: положительное число с плавающей точкой
    """
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Ошибка: число должно быть положительным.")
        except ValueError:
            print("Ошибка: введите число.")


if __name__ == '__main__':
    print("1 найти гипотенузу (по двум катетам)")
    print("2 найти катет (по катету и гипотенузе)")
    mode = input("Ваш выбор: ")

    if mode == '1':
        a = read_positive("Первый катет: ")
        b = read_positive("Второй катет: ")
        c = math.sqrt(a ** 2 + b ** 2)
        print(f"Гипотенуза: {c:.2f}")
    elif mode == '2':
        a = read_positive("Известный катет: ")
        c = read_positive("Гипотенуза: ")
        if a >= c:
            print("Ошибка: гипотенуза должна быть больше катета.")
        else:
            b = math.sqrt(c ** 2 - a ** 2)
            print(f"Второй катет: {b:.2f}")
    else:
        print("Неверный выбор.")
