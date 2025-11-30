import unittest
import sys
import os
import numpy as np
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.core.discordance import calculate_discordance_matrix, get_max_discordance
from src.models.decision_matrix import DecisionMatrix, Alternative, Criterion

class TestDiscordance(unittest.TestCase):
    
    def setUp(self):
        """Set up test data"""
        self.decision_matrix = np.array([
            [1.0, 2.0, 3.0],
            [2.0, 1.0, 2.0],
            [3.0, 3.0, 1.0]
        ])
        
        self.criteria_direction = ['max', 'max', 'min']
    
    def test_discordance_matrix(self):
        """Test discordance matrix calculation"""
        D = calculate_discordance_matrix(self.decision_matrix, self.criteria_direction)
        
        # Check shape
        self.assertEqual(D.shape, (3, 3, 3))
        
        # Check that values are between 0 and 1
        self.assertTrue((D >= 0).all() and (D <= 1).all())
        
        # Diagonal should be 0 for all criteria
        for k in range(3):
            self.assertEqual(D[0, 0, k], 0)
            self.assertEqual(D[1, 1, k], 0)
            self.assertEqual(D[2, 2, k], 0)
    
    def test_max_discordance(self):
        """Test maximum discordance calculation"""
        # Create a test discordance matrix
        D = np.zeros((2, 2, 3))
        D[0, 1, 0] = 0.1
        D[0, 1, 1] = 0.5
        D[0, 1, 2] = 0.3
        
        max_discordance = get_max_discordance(D, 0, 1)
        
        self.assertEqual(max_discordance, 0.5)
    
    def test_discordance_calculation_max_criteria(self):
        """Test discordance calculation for maximization criteria"""
        matrix = np.array([[1.0], [2.0]])  # 2 alternatives, 1 criterion
        directions = ['max']
        
        D = calculate_discordance_matrix(matrix, directions)
        
        # For max criterion, discordance when j is better than i
        # A2 is better than A1 for max criterion, so D[0,1,0] should be > 0
        self.assertGreater(D[0, 1, 0], 0)
        # A1 is worse than A2 for max criterion, so D[1,0,0] should be 0
        self.assertEqual(D[1, 0, 0], 0)
    
    def test_discordance_calculation_min_criteria(self):
        """Test discordance calculation for minimization criteria"""
        matrix = np.array([[1.0], [2.0]])  # 2 alternatives, 1 criterion
        directions = ['min']
        
        D = calculate_discordance_matrix(matrix, directions)
        
        # For min criterion, discordance when j is better than i
        # A1 is better than A2 for min criterion, so D[1,0,0] should be > 0
        self.assertGreater(D[1, 0, 0], 0)
        # A2 is worse than A1 for min criterion, so D[0,1,0] should be 0
        self.assertEqual(D[0, 1, 0], 0)

if __name__ == '__main__':
    unittest.main()