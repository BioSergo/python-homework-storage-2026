#!/usr/bin/env python3

def unique(numbers_list):
    """
    Проверяет список чисел на уникальность.
    :param numbers_list: Лист с числами
    :return: булевое значение
    """
    unique_num = set(numbers_list)
    return len(numbers_list) == len(unique_num)

if __name__ == "__main__":
    user_input = input("Введите числа через пробел:\n")
    users_num = user_input.split()

    flag = True
    numbers = []
    if not len(users_num) == 0:
        for var in users_num:
            try:
                num = int(var)
                numbers.append(num)
            except ValueError:
                print(f"Не целое число - {var}!")
                continue
    else:
        print("Список пуст!")
        flag = False

    if flag:
        result = unique(numbers)
        print(f"Числа уникальны? - {result}")






