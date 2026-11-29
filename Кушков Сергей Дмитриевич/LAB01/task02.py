#!/usr/bin/env python3

COURSES = (
    "Математический анализ",
    "Линейная алгебра",
    'Аллгоритмизация и программирование'
    "Физика",
    "Английский язык",
)

ERR_MESSAGE = "Вы не ввели ни одного студента."
MIN_GRADE = 3
MAX_GRADE = 5

def get_valid_grade(course_name):
    """
    Принимает от пользователя и проверяет
    на корректность оценки по запрашиваемому куру.

    :param course_name: Курс
    """
    while True:
        user_input = input(f"Введите оценку по предмету '{course_name}':\n ")

        try:
            grade = int(user_input)
            if MIN_GRADE <= grade <= MAX_GRADE:
                return grade
            else:
                print(f"Оценка должна быть от {MIN_GRADE} до {MAX_GRADE}.")
        except ValueError:
            print("Введите целое число")

def calculate_grades():
    """
    Запрашивает от пользователя студентов и расчитывает
    средний, макс, мин показатели среди всех оценок студентов.

    :return: Либо список с результатами, либо строку в случае ошибки
    """

    names_input = input("Введите имена студентов через пробел:\n").strip()
    student_names = names_input.split()

    if len(student_names) == 0:
        return ERR_MESSAGE

    students_data = {}

    for name in student_names:
        print(f"\nВвод оценок для студента: {name}")
        grades = []

        for course in COURSES:
            grade = get_valid_grade(course)
            grades.append(grade)

        students_data[name] = grades

    all_grades = []
    for grades_list in students_data.values():
        for g in grades_list:
            all_grades.append(g)

    average_grade = sum(all_grades) / len(all_grades)
    min_grade_found = min(all_grades)
    max_grade_found = max(all_grades)

    result_data = {"avr": average_grade, "min": min_grade_found, "max": max_grade_found}

    return result_data

if __name__ == "__main__":
    result = calculate_grades()

    if not result == ERR_MESSAGE:
        value_1, value_2, value_3 = result.values()
        print(f"Средний балл по всем студентам: {value_1}")
        print(f"Минимальная оценка: {value_2}")
        print(f"Максимальная оценка: {value_3}")
    else:
        print(result)



