#!/usr/bin/env python3

REPEAT_COUNT = 3
PROMPT_MESSAGE = "Введите число для возведения в квадрат (enter для выхода): "


def repeat(n: int):
    """
    Декоратор, который вызывает функцию n раз

    :param n: количество повторных вызовов функции
    :return: функция-декоратор
    """
    def decorator(func):
        """
        Внутренний декоратор, принимающий функцию

        :param func: декорируемая функция
        :return: функция-обертка (wrapper)
        """
        def wrapper(*args, **kwargs):
            """
            Обертка, выполняющая вызов функции n раз

            :param args: позиционные аргументы функции
            :param kwargs: именованные аргументы функции
            :return: список результатов всех вызовов
            """
            results = []
            for i in range(1, n + 1):
                print(f"  [Повтор {i}/{n}] Вызов {func.__name__}...")
                results.append(func(*args, **kwargs))
            return results
        return wrapper
    return decorator


@repeat(REPEAT_COUNT)
def square(num: int):
    """
    Возвращает квадрат числа

    :param num: число, которое нужно возвести в квадрат
    :return: квадрат числа
    """
    return num ** 2


if __name__ == "__main__":
    while True:
        vvod = input(PROMPT_MESSAGE).strip()

        if not vvod:
            break

        try:
            num = int(vvod)
        except ValueError:
            print(f"Ошибка: '{vvod}' не является целым числом. Попробуйте еще раз.")
            continue

        results = square(num)

        print("\nСписок результатов:")
        for idx, val in enumerate(results, start=1):
            print(f"  {idx}) {val}")
