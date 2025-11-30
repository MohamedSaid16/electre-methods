import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.models.decision_matrix import DecisionMatrix, Alternative, Criterion
from src.electre_ii import ElectreII

class TestElectreII(unittest.TestCase):
    
    def setUp(self):
        """Set up test data"""
        alternatives = [
            Alternative("A1", [100, 0.8, 0.9]),
            Alternative("A2", [120, 0.9, 0.7]),
            Alternative("A3", [110, 0.7, 0.8])
        ]
        
        criteria = [
            Criterion("Cost", 0.5, "min"),
            Criterion("Profitability", 0.3, "max"),
            Criterion("Sustainability", 0.2, "max")
        ]
        
        self.decision_matrix = DecisionMatrix(alternatives, criteria)
        self.electre_ii = ElectreII(self.decision_matrix)
    
    def test_calculate_matrices(self):
        """Test matrix calculations"""
        C, D = self.electre_ii.calculate_matrices()
        
        self.assertEqual(C.shape, (3, 3))
        self.assertEqual(D.shape, (3, 3, 3))
        
        # Concordance values should be between 0 and 1
        self.assertTrue((C >= 0).all() and (C <= 1).all())
    
    def test_strong_outranking(self):
        """Test strong outranking determination"""
        self.electre_ii.calculate_matrices()
        strong_outranking = self.electre_ii.determine_strong_outranking()
        
        self.assertEqual(strong_outranking.shape, (3, 3))
        # Diagonal should be 0
        self.assertEqual(strong_outranking[0, 0], 0)
    
    def test_weak_outranking(self):
        """Test weak outranking determination"""
        self.electre_ii.calculate_matrices()
        weak_outranking = self.electre_ii.determine_weak_outranking()
        
        self.assertEqual(weak_outranking.shape, (3, 3))
        # Diagonal should be 0
        self.assertEqual(weak_outranking[0, 0], 0)
    
    def test_ranking(self):
        """Test alternative ranking"""
        self.electre_ii.calculate_matrices()
        self.electre_ii.determine_strong_outranking()
        self.electre_ii.determine_weak_outranking()
        ranking = self.electre_ii.rank_alternatives()
        
        self.assertIsInstance(ranking, list)
        # Ranking should contain all alternatives
        self.assertEqual(len(ranking), 3)
        # All ranked alternatives should be valid
        alternative_names = self.decision_matrix.get_alternative_names()
        for alt in ranking:
            self.assertIn(alt, alternative_names)

if __name__ == '__main__':
    unittest.main()