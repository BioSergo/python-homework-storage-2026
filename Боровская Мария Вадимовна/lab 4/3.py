#!/usr/bin/env python3

from abc import ABC, abstractmethod
import random

ADULT_AGE = 18
PENSION_AGE = 65


class Person:
    """Человек"""

    def __init__(self, name, gender, age):
        """
        Инициализация данных человека

        :param name: имя человека
        :param gender: пол 'м' или 'ж'
        :param age: возраст
        :raises ValueError: если имя пустое
        :raises ValueError: если пол не 'м' и не 'ж'
        :raises ValueError: если возраст отрицательный
        """
        if not name:
            raise ValueError("имя не может быть пустым")
        if gender not in ["м", "ж"]:
            raise ValueError("пол должен быть 'м' или 'ж'")
        if age < 0:
            raise ValueError("возраст не может быть отрицательным")
        self._name = name
        self._gender = gender
        self._age = age

    @property
    def name(self):
        """
        Возвращает имя человека

        :return: имя человека
        """
        return self._name

    @name.setter
    def name(self, value):
        """
        Устанавливает имя с валидацией

        :param value: новое имя
        :raises ValueError: если имя пустое
        """
        if not value:
            raise ValueError("имя не может быть пустым")
        self._name = value

    @property
    def gender(self):
        """
        Возвращает пол человека

        :return: пол 'м' или 'ж'
        """
        return self._gender

    @gender.setter
    def gender(self, value):
        """
        Устанавливает пол с валидацией

        :param value: новый пол 'м' или 'ж'
        :raises ValueError: если пол не 'м' и не 'ж'
        """
        if value not in ["м", "ж"]:
            raise ValueError("пол должен быть 'м' или 'ж'")
        self._gender = value

    @property
    def age(self):
        """
        Возвращает возраст человека

        :return: возраст в годах
        """
        return self._age

    @age.setter
    def age(self, value):
        """
        Устанавливает возраст с валидацией

        :param value: новый возраст в годах
        :raises ValueError: если возраст отрицательный
        """
        if value < 0:
            raise ValueError("возраст не может быть отрицательным")
        self._age = value

    def __str__(self):
        """
        Выводит информацию о человеке

        :return: строка с именем, полом и возрастом
        """
        return f"{self.name}, пол: {self.gender}, возраст: {self.age}"

    def is_adult(self):
        """
        Проверяет совершеннолетие

        :return: True, если возраст не меньше ADULT_AGE, иначе False
        """
        return self.age >= ADULT_AGE

    @classmethod
    def from_vars(cls, name, gender, age):
        """
        Создаёт человека из переменных

        :param name: имя человека
        :param gender: пол 'м' или 'ж'
        :param age: возраст в годах
        :return: новый экземпляр класса cls
        """
        return cls(name, gender, age)


class Employee(Person, ABC):
    """Сотрудник"""

    def __init__(self, name, gender, age, position, salary, expenses):
        """
        Инициализация сотрудника с валидацией всех полей

        :param name: имя сотрудника
        :param gender: пол 'м' или 'ж'
        :param age: возраст в годах
        :param position: должность
        :param salary: зарплата
        :param expenses: расходы
        :raises ValueError: если имя пустое 
        :raises ValueError: если пол некорректен 
        :raises ValueError: если возраст отрицательный 
        :raises ValueError: если должность пустая
        :raises ValueError: если зарплата или расходы отрицательные
        """
        super().__init__(name, gender, age)
        if not position:
            raise ValueError("должность не может быть пустой")
        if salary < 0 or expenses < 0:
            raise ValueError("зарплата и расходы не могут быть отрицательными")
        self._position = position
        self._salary = salary
        self._expenses = expenses
        self._is_alive = True

    @property
    def position(self):
        """
        Возвращает должность

        :return: должность
        """
        return self._position

    @position.setter
    def position(self, value):
        """
        Устанавливает должность с валидацией

        :param value: новая должность
        :raises ValueError: если должность пустая
        """
        if not value:
            raise ValueError("должность не может быть пустой")
        self._position = value

    @property
    def salary(self):
        """
        Возвращает зарплату

        :return: зарплата
        """
        return self._salary

    @salary.setter
    def salary(self, value):
        """
        Устанавливает зарплату с валидацией

        :param value: новая зарплата
        :raises ValueError: если зарплата отрицательная
        """
        if value < 0:
            raise ValueError("зарплата не может быть отрицательной")
        self._salary = value

    @property
    def expenses(self):
        """
        Возвращает расходы

        :return: расходы
        """
        return self._expenses

    @expenses.setter
    def expenses(self, value):
        """
        Устанавливает расходы с валидацией

        :param value: новые расходы
        :raises ValueError: если расходы отрицательные
        """
        if value < 0:
            raise ValueError("расходы не могут быть отрицательными")
        self._expenses = value

    def __str__(self):
        """
        Выводит расширенную информацию о сотруднике

        :return: строка с базовой информацией, должностью и зарплатой
        """
        return f"{super().__str__()}, должность: {self.position}, зарплата: {self.salary}"

    def get_money_flow(self, months):
        """
        Считает приток денег за n месяцев

        :param months: количество месяцев
        :return: разница между зарплатой и расходами, умноженная на months
        """
        return (self.salary - self.expenses) * months

    def check_alive(self):
        """
        Проверяет, жив ли сотрудник

        :return: True, если расходы не превышают зарплату, иначе False
        """
        if self.expenses > self.salary:
            self._is_alive = False
            print(f"сотрудник {self.name} умер из-за долгов.")
        return self._is_alive

    def calculate_pension_savings(self):
        """
        Считает накопления до пенсии

        :return: накопления за оставшиеся до пенсии месяцы или 0,
                 если пенсионный возраст уже достигнут
        """
        months_to_pension = (PENSION_AGE - self.age) * 12
        return self.get_money_flow(months_to_pension) if months_to_pension > 0 else 0

    @abstractmethod
    def work(self):
        """
        Абстрактный метод работы

        :return: строка с описанием рабочего процесса
        """
        pass


class Manager(Employee):
    """Менеджер"""

    def __init__(self, name, gender, age, position, salary, expenses, subordinates):
        """
        Инициализация менеджера.

        :param name: имя менеджера
        :param gender: пол 'м' или 'ж'
        :param age: возраст в годах
        :param position: должность
        :param salary: зарплата
        :param expenses: расходы
        :param subordinates: список подчинённых
        """
        super().__init__(name, gender, age, position, salary, expenses)
        self._subordinates = subordinates

    @property
    def subordinates(self):
        """
        Возвращает список подчинённых

        :return: список подчинённых
        """
        return self._subordinates

    @subordinates.setter
    def subordinates(self, value):
        """
        Устанавливает список подчинённых

        :param value: новый список подчинённых
        """
        self._subordinates = value

    def __str__(self):
        """
        Выводит информацию о менеджере

        :return: строка с базовой информацией и количеством подчинённых
        """
        return f"{super().__str__()}, подчинённых: {len(self.subordinates)}"

    def work(self):
        """
        Имитация работы менеджера.

        :return: строка с описанием действия
        """
        return f"менеджер {self.name} подписывает документы."

    def hire(self, person):
        """
        Добавляет подчинённого

        :param person: подчинённый (имя или объект)
        """
        self.subordinates.append(person)

    def fire(self):
        """
        Увольняет последнего подчинённого (если список не пуст)
        """
        if self.subordinates:
            self.subordinates.pop()

    def meeting(self):
        """
        Проводит митинг

        :return: строка с описанием митинга и количеством подчинённых
        """
        return f"митинг.. {self.name} собрал {len(self.subordinates)} подчинённых."


class Developer(Employee):
    """Разработчик."""

    def __init__(self, name, gender, age, position, salary, expenses, languages):
        """
        Инициализация разработчика

        :param name: имя разработчика
        :param gender: пол 'м' или 'ж'
        :param age: возраст в годах
        :param position: должность
        :param salary: зарплата
        :param expenses: расходы
        :param languages: список языков программирования
        """
        super().__init__(name, gender, age, position, salary, expenses)
        self._languages = languages

    @property
    def languages(self):
        """
        Возвращает список языков программирования

        :return: список языков программирования
        """
        return self._languages

    @languages.setter
    def languages(self, value):
        """
        Устанавливает список языков программирования

        :param value: новый список языков программирования
        """
        self._languages = value

    def __str__(self):
        """
        Выводит информацию о разработчике

        :return: строка с базовой информацией и списком языков
        """
        return f"{super().__str__()}, языки: {', '.join(self.languages)}"

    def work(self):
        """
        Имитация работы разработчика

        :return: строка с описанием действия
        """
        lang = random.choice(self.languages) if self.languages else "Python"
        return f"разработчик {self.name} пишет код на {lang}."


class Designer(Employee):
    """Дизайнер"""

    def __init__(self, name, gender, age, position, salary, expenses, tools):
        """
        Инициализация дизайнера

        :param name: имя дизайнера
        :param gender: пол 'м' или 'ж'
        :param age: возраст в годах
        :param position: должность
        :param salary: зарплата
        :param expenses: расходы
        :param tools: список инструментов
        """
        super().__init__(name, gender, age, position, salary, expenses)
        self._tools = tools

    @property
    def tools(self):
        """
        Возвращает список инструментов

        :return: список инструментов
        """
        return self._tools

    @tools.setter
    def tools(self, value):
        """
        Устанавливает список инструментов

        :param value: новый список инструментов
        """
        self._tools = value

    def __str__(self):
        """
        Выводит информацию о дизайнере

        :return: строка с базовой информацией и списком инструментов
        """
        return f"{super().__str__()}, инструменты: {', '.join(self.tools)}"

    def work(self):
        """
        Имитация работы дизайнера.

        :return: строка с описанием действия и используемых инструментов
        """
        return f"дизайнер {self.name} работает с инструментами: {', '.join(self.tools)}."

    def create_mockup(self):
        """
        Создаёт макет

        :return: строка с описанием созданного макета и инструмента
        """
        tool = self.tools[0] if self.tools else "Figma"
        return f"дизайнер {self.name} создал макет в {tool}."


if __name__ == "__main__":
    menedzher = Manager("Евгений", "м", 60, "Директор", 120000, 60000, ["Иван", "Мария"])
    razrabotchik = Developer("Марина", "ж", 50, "Разработчик", 80000, 40000, ["Python", "C++"])
    dizayner = Designer("Александр", "м", 40, "Дизайнер", 70000, 50000, ["Figma", "Photoshop"])

    print("проверка валидации")
    try:
        Manager("Тест", "м", 30, "", 50000, 30000, [])
    except ValueError as oshibka:
        print(f"ошибка: {oshibka}")

    workers = (menedzher, razrabotchik, dizayner)

    print("информация о сотрудниках")
    for sotrudnik in workers:
        print(sotrudnik)

    print("работа (полиморфизм)")
    for sotrudnik in workers:
        print(sotrudnik.work())

    print("создание макета")
    print(dizayner.create_mockup())

    print("работа менеджера")
    menedzher.hire("Новый сотрудник")
    print(menedzher.meeting())
    menedzher.fire()

    print("проверка на смерть")
    bednyak = Developer("Василий", "м", 30, "Junior", 30000, 50000, ["Python"])
    bednyak.check_alive()
