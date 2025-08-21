import unittest
import mean_var_std
import numpy as np

class UnitTests(unittest.TestCase):
    def test_calculate(self):
        actual_results, actual_matriz = mean_var_std.calculate([2,6,2,8,4,0,1,5,7])
        expected = {'Média': [[3.67, 5.0, 3.0], [3.33, 4.0, 4.33], 3.89], 'Variância': [[9.56, 0.67, 8.67], [3.56, 10.67, 6.22], 6.99], 'Desvio Padrão': [[3.09, 0.82, 2.94], [1.89, 3.27, 2.49], 2.64], 'Máximo': [[8, 6, 7], [6, 8, 7], 8], 'Mínimo': [[1, 4, 0], [2, 0, 1], 0], 'Soma': [[11, 15, 9], [10, 12, 13], 35]}
        self.assertEqual(actual_results, expected)
        expected_matriz = np.array([[2, 6, 2], [8, 4, 0], [1, 5, 7]])
        np.testing.assert_array_equal(actual_matriz, expected_matriz)

    def test_calculate2(self):
        actual_results, actual_matriz = mean_var_std.calculate([9,1,5,3,3,3,2,9,0])
        expected = {'Média': [[4.67, 4.33, 2.67], [5.0, 3.0, 3.67], 3.89], 'Variância': [[9.56, 11.56, 4.22], [10.67, 0.0, 14.89], 9.21], 'Desvio Padrão': [[3.09, 3.4, 2.05], [3.27, 0.0, 3.86], 3.03], 'Máximo': [[9, 9, 5], [9, 3, 9], 9], 'Mínimo': [[2, 1, 0], [1, 3, 0], 0], 'Soma': [[14, 13, 8], [15, 9, 11], 35]}
        self.assertEqual(actual_results, expected)
        expected_matriz = np.array([[9, 1, 5], [3, 3, 3], [2, 9, 0]])
        np.testing.assert_array_equal(actual_matriz, expected_matriz)

    def test_calculate_with_few_digits(self):
        self.assertRaisesRegex(ValueError, "A lista deve conter nove números.", mean_var_std.calculate, [2,6,2,8,4,0,1,])

if __name__ == "__main__":
    unittest.main()