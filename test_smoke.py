import unittest


def average(values: list[float]) -> float:
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


class AverageTests(unittest.TestCase):
    def test_average_of_multiple_values(self) -> None:
        self.assertEqual(average([2, 4, 6]), 4)

    def test_average_of_one_value(self) -> None:
        self.assertEqual(average([3.5]), 3.5)

    def test_empty_values_raise_error(self) -> None:
        with self.assertRaises(ValueError):
            average([])


if __name__ == "__main__":
    unittest.main()
