# используется для сортировки
from operator import itemgetter


class House:
    """Дом"""
    def __init__(self, id, number, area, street_id):
        self.id = id
        self.number = number          # номер дома
        self.area = area              # общая площадь, м² (количественный признак)
        self.street_id = street_id    # ID улицы (связь один-ко-многим)


class Street:
    """Улица"""
    def __init__(self, id, name):
        self.id = id
        self.name = name


class HouseStreet:
    """
    'Дома улицы' для реализации
    связи многие-ко-многим
    """
    def __init__(self, street_id, house_id):
        self.street_id = street_id
        self.house_id = house_id


# Улицы
streets = [
    Street(1, 'улица Гагарина'),
    Street(2, 'Ленинский проспект'),
    Street(3, 'улица Чехова'),
    Street(4, 'бульвар Победы'),
]

# Дома
houses = [
    House(1, 'д. 5', 85.0, 1),
    House(2, 'д. 12', 120.5, 2),
    House(3, 'д. 7', 64.0, 3),
    House(4, 'д. 9', 98.5, 3),
    House(5, 'д. 15', 150.0, 3),
]

# Связь многие-ко-многим (угловые дома стоят сразу на нескольких улицах)
houses_streets = [
    HouseStreet(1, 1),
    HouseStreet(2, 2),
    HouseStreet(3, 3),
    HouseStreet(3, 4),
    HouseStreet(3, 5),

    HouseStreet(2, 1),
    HouseStreet(4, 2),
    HouseStreet(1, 5),
]


def main():
    """Основная функция"""

    # Соединение данных один-ко-многим
    one_to_many = [(h.number, h.area, s.name)
                   for s in streets
                   for h in houses
                   if h.street_id == s.id]

    # Соединение данных многие-ко-многим
    many_to_many_temp = [(s.name, hs.street_id, hs.house_id)
                         for s in streets
                         for hs in houses_streets
                         if s.id == hs.street_id]

    many_to_many = [(h.number, h.area, street_name)
                    for street_name, street_id, house_id in many_to_many_temp
                    for h in houses if h.id == house_id]

    print('Задание А1')
    # Список всех связанных домов и улиц, отсортированный по улицам
    res_11 = sorted(one_to_many, key=itemgetter(2))
    print(res_11)

    print('\nЗадание А2')
    res_12_unsorted = []
    # Перебираем все улицы
    for s in streets:
        # Список домов улицы
        s_houses = list(filter(lambda i: i[2] == s.name, one_to_many))
        # Если на улице есть дома
        if len(s_houses) > 0:
            # Площади домов улицы
            s_areas = [area for _, area, _ in s_houses]
            # Суммарная площадь домов улицы
            s_areas_sum = sum(s_areas)
            res_12_unsorted.append((s.name, s_areas_sum))

    # Сортировка по суммарной площади
    res_12 = sorted(res_12_unsorted, key=itemgetter(1), reverse=True)
    print(res_12)

    print('\nЗадание А3')
    res_13 = {}
    # Перебираем все улицы
    for s in streets:
        if 'улица' in s.name:
            # Список домов улицы
            s_houses = list(filter(lambda i: i[2] == s.name, many_to_many))
            # Только номера домов
            s_houses_numbers = [x for x, _, _ in s_houses]
            # Добавляем результат в словарь
            # ключ - улица, значение - список домов
            res_13[s.name] = s_houses_numbers

    print(res_13)


if __name__ == '__main__':
    main()
