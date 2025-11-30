import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.models.decision_matrix import DecisionMatrix, Alternative, Criterion
from src.electre_i import ElectreI

class TestElectreI(unittest.TestCase):
    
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
        self.electre_i = ElectreI(self.decision_matrix)
    
    def test_calculate_matrices(self):
        """Test matrix calculations"""
        C, D = self.electre_i.calculate_matrices()
        
        self.assertEqual(C.shape, (3, 3))
        self.assertEqual(D.shape, (3, 3, 3))
        
        # Concordance values should be between 0 and 1
        self.assertTrue((C >= 0).all() and (C <= 1).all())
    
    def test_outranking_determination(self):
        """Test outranking relation determination"""
        self.electre_i.calculate_matrices()
        outranking = self.electre_i.determine_outranking(0.75, 0.25)
        
        self.assertEqual(outranking.shape, (3, 3))
        # Diagonal should be 0 (no self-outranking)
        self.assertEqual(outranking[0, 0], 0)
        self.assertEqual(outranking[1, 1], 0)
        self.assertEqual(outranking[2, 2], 0)
    
    def test_kernel_calculation(self):
        """Test kernel calculation"""
        self.electre_i.calculate_matrices()
        self.electre_i.determine_outranking()
        kernel = self.electre_i.get_kernel()
        
        self.assertIsInstance(kernel, list)
        # Kernel should contain valid alternative names
        alternative_names = self.decision_matrix.get_alternative_names()
        for alt in kernel:
            self.assertIn(alt, alternative_names)

if __name__ == '__main__':
    unittest.main()