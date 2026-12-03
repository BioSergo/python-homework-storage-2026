#!/usr/bin/env python3

COURSES = ("Математика", "Физика", "Программирование", "История", "Английский")


def read_grade(course):
     """
    запрашивает у пользователя оценку по курсу
    :param course: название курса
    :return: целая оценка от 3 до 5
    """
    while True:
        try:
            grade_str = input(f"  {course}: ")
            grade = int(grade_str)
            if 3 <= grade <= 5:
                return grade
            print("Ошибка: оценка должна быть от 3 до 5.")
        except ValueError:
            print("Ошибка: введите целое число.")


if __name__ == '__main__':
    students = {}

    while True:
        name = input("Имя студента (или Enter для выхода): ").strip()
        if not name:
            break

        print(f"Введите оценки для {name} по курсам:")
        grades = [read_grade(course) for course in COURSES]
        students[name] = grades

    if not students:
        print("Нет данных о студентах.")
    else:
        all_grades = [g for grades in students.values() for g in grades]
        print(f"\nСредний балл: {sum(all_grades) / len(all_grades):.2f}")
        print(f"Минимальная оценка: {min(all_grades)}")
        print(f"Максимальная оценка: {max(all_grades)}")
