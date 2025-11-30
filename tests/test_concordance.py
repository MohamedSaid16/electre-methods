import unittest
import sys
import os
import numpy as np
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.core.concordance import calculate_concordance_matrices, calculate_concordance_index, check_concordance_condition
from src.models.decision_matrix import DecisionMatrix, Alternative, Criterion

class TestConcordance(unittest.TestCase):
    
    def setUp(self):
        """Set up test data"""
        alternatives = [
            Alternative("A1", [1.0, 2.0, 3.0]),
            Alternative("A2", [2.0, 1.0, 2.0]),
            Alternative("A3", [3.0, 3.0, 1.0])
        ]
        
        criteria = [
            Criterion("C1", 0.4, "max"),
            Criterion("C2", 0.35, "max"),
            Criterion("C3", 0.25, "min")
        ]
        
        self.decision_matrix = DecisionMatrix(alternatives, criteria)
        self.normalized_matrix = np.array([
            [0.0, 0.5, 0.0],
            [0.5, 0.0, 0.5],
            [1.0, 1.0, 1.0]
        ])
    
    def test_concordance_matrices(self):
        """Test concordance matrix calculation"""
        weights = [0.4, 0.35, 0.25]
        criteria_direction = ['max', 'max', 'min']
        
        C_plus, C_equal = calculate_concordance_matrices(
            self.normalized_matrix, weights, criteria_direction
        )
        
        self.assertEqual(C_plus.shape, (3, 3))
        self.assertEqual(C_equal.shape, (3, 3))
        
        # Check that values are between 0 and 1
        self.assertTrue((C_plus >= 0).all() and (C_plus <= 1).all())
        self.assertTrue((C_equal >= 0).all() and (C_equal <= 1).all())
        
        # Diagonal should be 0
        self.assertEqual(C_plus[0, 0], 0)
        self.assertEqual(C_equal[0, 0], 0)
    
    def test_concordance_index(self):
        """Test concordance index calculation"""
        C_plus = np.array([
            [0, 0.6, 0.3],
            [0.4, 0, 0.7],
            [0.8, 0.2, 0]
        ])
        
        C_equal = np.array([
            [0, 0.1, 0.2],
            [0.1, 0, 0.0],
            [0.0, 0.3, 0]
        ])
        
        C = calculate_concordance_index(C_plus, C_equal)
        
        expected = np.array([
            [0, 0.7, 0.5],
            [0.5, 0, 0.7],
            [0.8, 0.5, 0]
        ])
        
        np.testing.assert_array_almost_equal(C, expected)
    
    def test_concordance_condition(self):
        """Test concordance condition check"""
        # Case where C_ij >= C_ji
        self.assertTrue(check_concordance_condition(0.7, 0.3))
        self.assertTrue(check_concordance_condition(0.5, 0.5))
        
        # Case where C_ij < C_ji
        self.assertFalse(check_concordance_condition(0.3, 0.7))

if __name__ == '__main__':
    unittest.main()