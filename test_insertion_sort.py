import unittest
from insertion_sort import insertion_sort, insertion_sort_by_key


class TestInsertionSort(unittest.TestCase):

    def test_small_array(self):
        numbers = [5, 2, 4, 6, 1, 3]
        self.assertEqual(insertion_sort(numbers), [1, 2, 3, 4, 5, 6])

    def test_large_array(self):
        numbers = [45, 12, 89, 33, 72, 10, 5, 99, 41, 28, 63, 17]
        self.assertEqual(insertion_sort(numbers), [5, 10, 12, 17, 28, 33, 41, 45, 63, 72, 89, 99])

    def test_nearly_sorted_array(self):
        numbers = [1, 2, 3, 5, 4, 6, 7, 8]
        self.assertEqual(insertion_sort(numbers), [1, 2, 3, 4, 5, 6, 7, 8])

    def test_reversed_array(self):
        numbers = [8, 7, 6, 5, 4, 3, 2, 1]
        self.assertEqual(insertion_sort(numbers), [1, 2, 3, 4, 5, 6, 7, 8])

    def test_identical_values(self):
        numbers = [7, 7, 7, 7]
        self.assertEqual(insertion_sort(numbers), [7, 7, 7, 7])

    def test_empty_array(self):
        numbers = []
        self.assertEqual(insertion_sort(numbers), [])

    def test_single_element_array(self):
        numbers = [10]
        self.assertEqual(insertion_sort(numbers), [10])

    def test_stability_with_tuples(self):
        items = [(2, "A"), (1, "B"), (2, "C"), (1, "D"), (2, "E")]
        expected = [(1, "B"), (1, "D"), (2, "A"), (2, "C"), (2, "E")]
        self.assertEqual(insertion_sort_by_key(items, 0), expected)


if __name__ == "__main__":
    unittest.main()
