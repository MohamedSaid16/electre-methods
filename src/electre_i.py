import numpy as np
from typing import List, Dict, Tuple, Set
from .core.concordance import calculate_concordance_matrices, calculate_concordance_index
from .core.discordance import calculate_discordance_matrix, get_max_discordance
from .core.normalization import normalize_decision_matrix
from .core.validation import validate_thresholds
from .models.decision_matrix import DecisionMatrix

class ElectreI:
    def __init__(self, decision_matrix: DecisionMatrix):
        self.decision_matrix = decision_matrix
        self.decision_matrix.validate()
        
        self.normalized_matrix = None
        self.C_plus = None
        self.C_equal = None
        self.C = None
        self.D = None
        self.outranking = None
        
    def calculate_matrices(self):
        """Calculate all required matrices for ELECTRE I"""
        # Normalize decision matrix
        self.normalized_matrix = normalize_decision_matrix(
            self.decision_matrix.matrix,
            self.decision_matrix.get_directions()
        )
        
        # Calculate concordance matrices
        self.C_plus, self.C_equal = calculate_concordance_matrices(
            self.normalized_matrix,
            self.decision_matrix.get_weights(),
            self.decision_matrix.get_directions()
        )
        
        # Calculate concordance index
        self.C = calculate_concordance_index(self.C_plus, self.C_equal)
        
        # Calculate discordance matrix
        self.D = calculate_discordance_matrix(
            self.normalized_matrix,
            self.decision_matrix.get_directions()
        )
        
        return self.C, self.D
    
    def determine_outranking(self, c_threshold: float = 0.75, d_threshold: float = 0.25) -> np.ndarray:
        """
        Determine outranking relations based on thresholds
        
        Args:
            c_threshold: Concordance threshold
            d_threshold: Discordance threshold
        
        Returns:
            Outranking matrix (1 = outranks, 0 = does not outrank)
        """
        validate_thresholds({'concordance': c_threshold, 'discordance': d_threshold}, 'electre_i')
        
        n = len(self.decision_matrix.alternatives)
        self.outranking = np.zeros((n, n), dtype=int)
        
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                
                # Get maximum discordance for this pair
                max_discordance = get_max_discordance(self.D, i, j)
                
                # Check outranking conditions
                if (self.C[i, j] >= c_threshold and 
                    max_discordance <= d_threshold):
                    self.outranking[i, j] = 1
        
        return self.outranking
    
    def get_kernel(self) -> List[str]:
        """
        Find the kernel (set of non-dominated alternatives)
        
        Returns:
            List of alternative names in the kernel
        """
        if self.outranking is None:
            raise ValueError("Must calculate outranking relations first")
        
        n = len(self.decision_matrix.alternatives)
        kernel_indices = []
        
        # Find alternatives that are not dominated by any other
        for j in range(n):
            dominated = False
            for i in range(n):
                if i != j and self.outranking[i, j] == 1:
                    dominated = True
                    break
            if not dominated:
                kernel_indices.append(j)
        
        return [self.decision_matrix.alternatives[i].name for i in kernel_indices]
    
    def get_dominance_relations(self) -> List[Tuple[str, str]]:
        """
        Get list of dominance relations (who outranks whom)
        
        Returns:
            List of tuples (dominant, dominated)
        """
        if self.outranking is None:
            raise ValueError("Must calculate outranking relations first")
        
        relations = []
        n = len(self.decision_matrix.alternatives)
        
        for i in range(n):
            for j in range(n):
                if i != j and self.outranking[i, j] == 1:
                    dominant = self.decision_matrix.alternatives[i].name
                    dominated = self.decision_matrix.alternatives[j].name
                    relations.append((dominant, dominated))
        
        return relations