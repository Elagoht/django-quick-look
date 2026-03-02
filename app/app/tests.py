from django.test import SimpleTestCase
from app import calc


class CalcTest(SimpleTestCase):
    def test_add_numbers(self):
        self.assertEqual(
            calc.add(1, 5),
            6
        )

    def test_diff(self):
        self.assertEqual(
            calc.diff(2, 6),
            4
        )
