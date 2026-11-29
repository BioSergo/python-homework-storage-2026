#!/usr/bin/env python3

MODE_HYPOTENUSE = "1"
MODE_CATHETUS = "2"
SQUARE_ROOT = 0.5
SQUARE = 2


def valid_int(prompt_text):
    """
    Принимает и проверяет числа от пользователя.

    :param prompt_text:
    :return:
    """
    while True:
        raw_value = input(prompt_text)
        try:
            number = float(raw_value)
            if number <= 0:
                print("Длина стороны должна быть больше нуля.")
            else:
                return number
        except ValueError:
            print("Только целые числа")


def find_hyp(cath_a, cath_b):
    """
    Вычисляет гипотенузу.

    :param cath_a: Известный катет
    :param cath_b: Известный катет
    :return: Значение гипотенузы
    """
    result = (cath_a ** SQUARE + cath_b ** SQUARE) ** SQUARE_ROOT
    return result


def find_cath(hyp, cath_a):
    """
    Вычисляет неизвестный катет.

    :param hyp: Гипотенуза
    :param cath_a: Известный катет
    :return: Неизвестный катет
    """
    result = (hyp ** SQUARE - cath_a ** SQUARE) ** SQUARE_ROOT
    return result


if __name__ == "__main__":

    print(f"{MODE_HYPOTENUSE} - Гипотенузу")
    print(f"{MODE_CATHETUS} - Второй катет")

    mode = input("Введите номер режима:\n").strip()

    if mode == MODE_HYPOTENUSE:
        a = valid_int("Введите длину первого катета:\n")
        b = valid_int("Введите длину второго катета:\n")
        c = find_hyp(a, b)
        print(f"Длина гипотенузы: {c}")

    elif mode == MODE_CATHETUS:
        c = valid_int("Введите длину гипотенузы:\n")
        a = valid_int("Введите длину известного катета:\n")

        if c <= a:
            print("Гипотенуза должна быть длиннее катета")
        else:
            b = find_cath(c, a)
            print(f"Длина второго катета: {b}")
    else:
        print("Такого режима нет!")



