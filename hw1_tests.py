"""CSC 1001 - Programming Assignment 1: student-written unit tests.

Create at least TWO separate, meaningful unit tests for each function.
The sixteen methods below are ONLY PLACEHOLDERS: they are not real tests.

Replace each self.fail(...) with test inputs, a call to the appropriate
hw1 function, and unittest assertions about its expected output.
Use methods like self.assertEqual(...) or self.assertAlmostEqual(...).

IMPORTANT: The initial test failures are intentional until you write tests
and implement the functions in hw1.py. Do not simply delete the tests.
"""

import unittest

import data
import hw1


class TestHomework1(unittest.TestCase):

    # Part 1: vowel_count
    def test_vowel_count_case_insensitive(self):
        self.assertEqual(hw1.vowel_count("Apple AEIOU xyz"), 7)

    def test_vowel_count_empty_string(self):
        self.assertEqual(hw1.vowel_count(""), 0)
        self.assertEqual(hw1.vowel_count("rhythm"), 0)

    # Part 2: short_lists
    def test_short_lists_mixed_lengths(self):
        items = [[1], [2, 3], [], [4, 5, 6], [7, 8]]
        self.assertEqual(hw1.short_lists(items), [[2, 3], [7, 8]])
        self.assertEqual(items, [[1], [2, 3], [], [4, 5, 6], [7, 8]])
        self.assertIsNot(hw1.short_lists(items), items)

    def test_short_lists_no_matching_lengths(self):
        self.assertEqual(hw1.short_lists([[], [1], [2, 3, 4]]), [])
        self.assertEqual(hw1.short_lists([]), [])

    # Part 3: ascending_pairs
    def test_ascending_pairs_reversed_pairs(self):
        items = [[9, 2], [1, 3], [5, 5], [0, -4]]
        self.assertEqual(hw1.ascending_pairs(items), [[2, 9], [1, 3], [5, 5], [-4, 0]])
        self.assertEqual(items, [[9, 2], [1, 3], [5, 5], [0, -4]])

    def test_ascending_pairs_other_lengths_unchanged(self):
        items = [[], [4], [3, 1, 2]]
        self.assertEqual(hw1.ascending_pairs(items), items)
        self.assertIsNot(hw1.ascending_pairs(items), items)
        self.assertEqual(hw1.ascending_pairs([]), [])

    # Part 4: add_prices
    def test_add_prices_no_cents_carry(self):
        first = data.Price(3, 20)
        second = data.Price(2, 30)
        result = hw1.add_prices(first, second)
        self.assertEqual(result, data.Price(5, 50))
        self.assertIsNot(result, first)
        self.assertIsNot(result, second)
        self.assertEqual(first, data.Price(3, 20))
        self.assertEqual(second, data.Price(2, 30))

    def test_add_prices_with_cents_carry(self):
        self.assertEqual(hw1.add_prices(data.Price(3, 75), data.Price(2, 50)), data.Price(6, 25))
        self.assertEqual(hw1.add_prices(data.Price(0, 50), data.Price(0, 50)), data.Price(1, 0))

    # Part 5: rectangle_area
    def test_rectangle_area_standard_rectangle(self):
        rectangle = data.Rectangle(data.Point(1, 6), data.Point(5, 3))
        self.assertAlmostEqual(hw1.rectangle_area(rectangle), 12)

    def test_rectangle_area_negative_coordinates(self):
        rectangle = data.Rectangle(data.Point(-5, -1), data.Point(-1, -3.5))
        self.assertAlmostEqual(hw1.rectangle_area(rectangle), 10)

    # Part 6: books_by_author
    def test_books_by_author_matching_authors(self):
        first = data.Book(["Ada", "Sam"], "Python")
        second = data.Book(["Alex"], "Math")
        third = data.Book(["Ada"], "Computing")
        self.assertEqual(hw1.books_by_author("Ada", [first, second, third]), [first, third])

    def test_books_by_author_no_matches(self):
        books = [data.Book(["Ada"], "Python")]
        self.assertEqual(hw1.books_by_author("Sam", books), [])
        self.assertEqual(hw1.books_by_author("Ada", []), [])

    # Part 7: circle_bound
    def test_circle_bound_square(self):
        rectangle = data.Rectangle(data.Point(-1, 1), data.Point(1, -1))
        circle = hw1.circle_bound(rectangle)
        self.assertEqual(circle.center, data.Point(0, 0))
        self.assertAlmostEqual(circle.radius, 2 ** 0.5)

    def test_circle_bound_non_square_rectangle(self):
        rectangle = data.Rectangle(data.Point(2, 8), data.Point(8, 0))
        circle = hw1.circle_bound(rectangle)
        self.assertEqual(circle.center, data.Point(5, 4))
        self.assertAlmostEqual(circle.radius, 5)

    # Part 8: below_pay_average
    def test_below_pay_average_different_pay_rates(self):
        employees = [data.Employee("Ada", 10), data.Employee("Sam", 20),
                     data.Employee("Alex", 30)]
        self.assertEqual(hw1.below_pay_average(employees), ["Ada"])
        self.assertEqual(hw1.below_pay_average([data.Employee("Ada", 20),
                                              data.Employee("Sam", 20)]), [])

    def test_below_pay_average_empty_list(self):
        self.assertEqual(hw1.below_pay_average([]), [])


if __name__ == '__main__':
    unittest.main()
