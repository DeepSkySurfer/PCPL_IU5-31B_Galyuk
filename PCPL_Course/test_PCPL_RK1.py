import unittest

from PCPL_RK1 import (House, Street, HouseStreet,
                      get_one_to_many, get_many_to_many,
                      task_a1, task_a2, task_a3)


class TestRK1(unittest.TestCase):
    """Модульные тесты запросов рубежного контроля №1"""

    def setUp(self):
        # Небольшой тестовый набор, не зависящий от данных программы
        self.streets = [
            Street(1, 'улица Б'),
            Street(2, 'проспект А'),
            Street(3, 'улица без домов'),
        ]
        self.houses = [
            House(1, 'д. 1', 50.0, 1),
            House(2, 'д. 2', 200.0, 2),
            House(3, 'д. 3', 70.0, 1),
        ]
        self.houses_streets = [
            HouseStreet(1, 1),
            HouseStreet(1, 3),
            HouseStreet(2, 2),
            HouseStreet(2, 1),
        ]

    def test_task_a1_sorted_by_street(self):
        """А1: все пары «дом — улица», отсортированные по улицам"""
        one_to_many = get_one_to_many(self.streets, self.houses)
        self.assertEqual(task_a1(one_to_many), [
            ('д. 2', 200.0, 'проспект А'),
            ('д. 1', 50.0, 'улица Б'),
            ('д. 3', 70.0, 'улица Б'),
        ])

    def test_task_a2_total_area_descending(self):
        """А2: суммарная площадь по убыванию, улицы без домов пропущены"""
        one_to_many = get_one_to_many(self.streets, self.houses)
        self.assertEqual(task_a2(self.streets, one_to_many), [
            ('проспект А', 200.0),
            ('улица Б', 120.0),
        ])

    def test_task_a3_only_streets_with_word(self):
        """А3: только «улицы» и их дома по связи многие-ко-многим"""
        many_to_many = get_many_to_many(
            self.streets, self.houses, self.houses_streets)
        self.assertEqual(task_a3(self.streets, many_to_many), {
            'улица Б': ['д. 1', 'д. 3'],
            'улица без домов': [],
        })


if __name__ == '__main__':
    unittest.main()
