#!/usr/bin/env python3

MIN_SPEED = 0
MIN_CAPACITY = 1
SPEED_THRESHOLD = 60


class Transport:
    """Базовый класс транспорта"""

    def __init__(self, speed, capacity):
        """
        Инициализация с проверкой

        :param speed: скорость транспорта в км/ч
        :param capacity: ёмкость транспорта в чел
        """
        if speed < MIN_SPEED:
            raise ValueError("скорость не может быть отрицательной")
        if capacity < MIN_CAPACITY:
            raise ValueError("ёмкость должна быть больше нуля")
        self._speed = speed
        self._capacity = capacity

    @property
    def speed(self):
        """
        Возвращает скорость транспорта

        :return: скорость в км/ч
        """
        return self._speed

    @speed.setter
    def speed(self, value):
        """
        Устанавливает скорость транспорта с валидацией

        :param value: новая скорость в км/ч
        :raises ValueError: если скорость отрицательная
        """
        if value < MIN_SPEED:
            raise ValueError("скорость не может быть отрицательной")
        self._speed = value

    @property
    def capacity(self):
        """
        Возвращает ёмкость транспорта

        :return: ёмкость в чел
        """
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        """
        Устанавливает ёмкость транспорта с валидацией

        :param value: новая ёмкость в чел
        :raises ValueError: если ёмкость меньше MIN_CAPACITY
        """
        if value < MIN_CAPACITY:
            raise ValueError("ёмкость должна быть больше нуля")
        self._capacity = value

    def __str__(self):
        """
        Выводит характеристики транспорта

        :return: строка с описанием скорости и ёмкости транспорта
        """
        return f"транспорт: скорость {self.speed} км/ч, ёмкость {self.capacity} чел."

    def is_fast(self):
        """
        Проверяет, является ли транспорт быстрым

        :return: True, если скорость больше SPEED_THRESHOLD, иначе False
        """
        return self.speed > SPEED_THRESHOLD

    @classmethod
    def from_dict(cls, data):
        """
        Создаёт экземпляр транспорта из словаря

        :param data: словарь с ключами "speed" и "capacity"
        :return: новый экземпляр класса cls
        """
        return cls(data.get("speed"), data.get("capacity"))


class Bus(Transport):
    """Автобус."""

    def __init__(self, speed, capacity, route):
        """
        Инициализация автобуса

        :param speed: скорость автобуса в км/ч
        :param capacity: ёмкость автобуса в чел
        :param route: номер или название маршрута
        """
        super().__init__(speed, capacity)
        self._route = route

    @property
    def route(self):
        """
        Возвращает маршрут автобуса

        :return: номер или название маршрута
        """
        return self._route

    @route.setter
    def route(self, value):
        """
        Устанавливает маршрут автобуса

        :param value: новый номер или название маршрута
        """
        self._route = value

    def __str__(self):
        """
        Выводит характеристики автобуса

        :return: строка с описанием автобуса, включая маршрут
        """
        return f"автобус. {super().__str__()}. маршрут: {self.route}"


class Truck(Transport):
    """Грузовик"""

    def __init__(self, speed, capacity, max_weight, cost_per_km):
        """
        Инициализация грузовика

        :param speed: скорость грузовика в км/ч
        :param capacity: ёмкость грузовика в чел
        :param max_weight: грузоподъёмность в тоннах
        :param cost_per_km: стоимость километра в рублях
        """
        super().__init__(speed, capacity)
        self._max_weight = max_weight
        self._cost_per_km = cost_per_km

    @property
    def max_weight(self):
        """
        Возвращает грузоподъёмность грузовика

        :return: грузоподъёмность в тоннах
        """
        return self._max_weight

    @max_weight.setter
    def max_weight(self, value):
        """
        Устанавливает грузоподъёмность с валидацией

        :param value: новая грузоподъёмность в тоннах
        :raises ValueError: если грузоподъёмность отрицательная
        """
        if value < 0:
            raise ValueError("грузоподъёмность не может быть отрицательной")
        self._max_weight = value

    @property
    def cost_per_km(self):
        """
        Возвращает стоимость километра

        :return: стоимость километра в рублях
        """
        return self._cost_per_km

    @cost_per_km.setter
    def cost_per_km(self, value):
        """
        Устанавливает стоимость километра с валидацией

        :param value: новая стоимость километра в рублях
        :raises ValueError: если стоимость отрицательная
        """
        if value < 0:
            raise ValueError("стоимость километра не может быть отрицательной")
        self._cost_per_km = value

    @classmethod
    def from_dict(cls, data):
        """
        Создаёт грузовик из словаря

        :param data: словарь с ключами "speed", "capacity",
        "max_weight", "cost_per_km"
        :return: новый экземпляр грузовика
        """
        return cls(
            data.get("speed"),
            data.get("capacity"),
            data.get("max_weight"),
            data.get("cost_per_km"),
        )

    def calculate_delivery_cost(self, distance):
        """
        Считает стоимость доставки.

        :param distance: расстояние в км
        :return: стоимость доставки в рублях
        """
        return distance * self.cost_per_km

    def __str__(self):
        """
        Выводит характеристики грузовика

        :return: строка с описанием грузовика, включая грузоподъёмность
        """
        return f"грузовик. {super().__str__()}. грузоподъёмность: {self.max_weight} т."


class Taxi(Transport):
    """Такси"""

    def __init__(self, speed, capacity, tariff):
        """
        Инициализация такси

        :param speed: скорость такси в км/ч
        :param capacity: ёмкость такси в чел
        :param tariff: тариф в рублях за км
        """
        super().__init__(speed, capacity)
        self._tariff = tariff

    @property
    def tariff(self):
        """
        Возвращает тариф такси

        :return: тариф в рублях за км
        """
        return self._tariff

    @tariff.setter
    def tariff(self, value):
        """
        Устанавливает тариф с валидацией

        :param value: новый тариф в рублях за км
        :raises ValueError: если тариф отрицательный
        """
        if value < 0:
            raise ValueError("тариф не может быть отрицательным")
        self._tariff = value

    def calculate_trip_cost(self, distance):
        """
        Считает стоимость поездки

        :param distance: расстояние в км
        :return: стоимость поездки в рублях
        """
        return distance * self.tariff

    def __str__(self):
        """
        Выводит характеристики такси

        :return: строка с описанием такси, включая тариф
        """
        return f"такси. {super().__str__()}. тариф: {self.tariff} руб/км."


if __name__ == "__main__":
    avtobus = Bus(50, 30, "№15")
    taksi = Taxi(80, 4, 20)

    gruzovik = Truck.from_dict({"speed": 70, "capacity": 2, "max_weight": 10, "cost_per_km": 50})
    print(f"Создан грузовик: {gruzovik.__str__()}")

    print(f"\nВызов from_dict напрямую у класса: {Transport.from_dict({'speed': 10, 'capacity': 5}).__str__()}")

    print("проверки ошибок")
    try:
        Bus(-10, 30, "№1")
    except ValueError as oshibka:
        print(f"ошибка скорости: {oshibka}")

    try:
        Bus(50, 0, "№2")
    except ValueError as oshibka:
        print(f"ошибка ёмкости: {oshibka}")

    print("полиморфизм")
    for transport in (avtobus, gruzovik, taksi):
        print(transport.__str__())
        if transport.is_fast():
            print("ура быстрый!")
