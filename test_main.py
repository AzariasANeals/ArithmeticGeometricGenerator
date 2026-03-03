import unittest
from main import arithmetic_sequence, geometric_sequence  # Import your functions


class TestSequenceGenerators(unittest.TestCase):

    # Arithmetic Sequence Tests

    def test_arithmetic_normal_positive_diff(self):
        # Normal case: positive difference
        result = arithmetic_sequence(5, 3, 5)
        expected = [5, 8, 11, 14, 17]
        self.assertEqual(result, expected)
        self.assertEqual(sum(result), 55)

    def test_arithmetic_normal_negative_diff(self):
        # Normal case: negative difference
        result = arithmetic_sequence(20, -4, 5)
        expected = [20, 16, 12, 8, 4]
        self.assertEqual(result, expected)
        self.assertEqual(sum(result), 60)

    def test_arithmetic_edge_one_term(self):
        # Edge case: only 1 term
        result = arithmetic_sequence(10, 5, 1)
        expected = [10]
        self.assertEqual(result, expected)
        self.assertEqual(sum(result), 10)

    def test_arithmetic_edge_zero_difference(self):
        # Edge case: difference is zero
        result = arithmetic_sequence(9, 0, 4)
        expected = [9, 9, 9, 9]
        self.assertEqual(result, expected)
        self.assertEqual(sum(result), 36)

    # Geometric Sequence Tests

    def test_geometric_normal_ratio(self):
        # Normal case: ratio > 1
        result = geometric_sequence(2, 3, 4)
        expected = [2, 6, 18, 54]
        self.assertEqual(result, expected)
        self.assertEqual(sum(result), 80)
        product = 1
        for x in result:
            product *= x
        self.assertEqual(product, 11664)

    def test_geometric_edge_ratio_one(self):
        # Edge case: ratio = 1 (constant sequence)
        result = geometric_sequence(7, 1, 5)
        expected = [7, 7, 7, 7, 7]
        self.assertEqual(result, expected)
        self.assertEqual(sum(result), 35)
        product = 1
        for x in result:
            product *= x
        self.assertEqual(product, 16807)

    def test_geometric_edge_zero_ratio(self):
        # Edge case: ratio = 0 (all terms except first are zero)
        result = geometric_sequence(5, 0, 4)
        expected = [5, 0, 0, 0]
        self.assertEqual(result, expected)
        self.assertEqual(sum(result), 5)
        product = 1
        for x in result:
            product *= x
        self.assertEqual(product, 0)

    def test_geometric_negative_ratio(self):
        # Edge case: negative ratio
        result = geometric_sequence(3, -2, 4)
        expected = [3, -6, 12, -24]
        self.assertEqual(result, expected)
        self.assertEqual(sum(result), -15)
        product = 1
        for x in result:
            product *= x
        self.assertEqual(product, 5184)


if __name__ == "__main__":
    unittest.main()