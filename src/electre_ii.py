import numpy as np
from typing import List, Dict, Tuple, Set
from .core.concordance import calculate_concordance_matrices, calculate_concordance_index, check_concordance_condition
from .core.discordance import calculate_discordance_matrix, get_max_discordance
from .core.normalization import normalize_decision_matrix
from .core.validation import validate_thresholds
from .models.decision_matrix import DecisionMatrix

class ElectreII:
    def __init__(self, decision_matrix: DecisionMatrix):
        self.decision_matrix = decision_matrix
        self.decision_matrix.validate()
        
        self.normalized_matrix = None
        self.C_plus = None
        self.C_equal = None
        self.C = None
        self.D = None
        self.strong_outranking = None
        self.weak_outranking = None
        
    def calculate_matrices(self):
        """Calculate all required matrices for ELECTRE II"""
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
    
    def determine_strong_outranking(self, sc1: float = 0.75, sd2: float = 0.3) -> np.ndarray:
        """
        Determine strong outranking relations
        
        Args:
            sc1: Strong concordance threshold
            sd2: Strong discordance threshold
        
        Returns:
            Strong outranking matrix
        """
        n = len(self.decision_matrix.alternatives)
        self.strong_outranking = np.zeros((n, n), dtype=int)
        
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                
                # Check ELECTRE II conditions for strong outranking
                condition1 = check_concordance_condition(self.C[i, j], self.C[j, i])
                condition2 = self.C[i, j] >= sc1
                condition3 = True
                
                # Check discordance for all criteria
                for k in range(self.D.shape[2]):
                    if self.D[i, j, k] > sd2:
                        condition3 = False
                        break
                
                if condition1 and condition2 and condition3:
                    self.strong_outranking[i, j] = 1
        
        return self.strong_outranking
    
    def determine_weak_outranking(self, sc3: float = 0.5, sd1: float = 0.5) -> np.ndarray:
        """
        Determine weak outranking relations
        
        Args:
            sc3: Weak concordance threshold
            sd1: Weak discordance threshold
        
        Returns:
            Weak outranking matrix
        """
        n = len(self.decision_matrix.alternatives)
        self.weak_outranking = np.zeros((n, n), dtype=int)
        
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                
                # Check ELECTRE II conditions for weak outranking
                condition1 = check_concordance_condition(self.C[i, j], self.C[j, i])
                condition2 = self.C[i, j] >= sc3
                condition3 = True
                
                # Check discordance for all criteria
                for k in range(self.D.shape[2]):
                    if self.D[i, j, k] > sd1:
                        condition3 = False
                        break
                
                if condition1 and condition2 and condition3:
                    self.weak_outranking[i, j] = 1
        
        return self.weak_outranking
    
    def rank_alternatives(self) -> List[str]:
        """
        Rank alternatives using ELECTRE II ranking procedure
        
        Returns:
            List of alternative names in ranking order (best first)
        """
        if self.strong_outranking is None or self.weak_outranking is None:
            raise ValueError("Must calculate outranking relations first")
        
        n = len(self.decision_matrix.alternatives)
        alternatives = self.decision_matrix.get_alternative_names()
        ranked = []
        remaining = set(range(n))
        
        while remaining:
            # Find non-outranked alternatives in strong graph
            non_outranked_strong = set()
            for j in remaining:
                outranked = False
                for i in remaining:
                    if i != j and self.strong_outranking[i, j] == 1:
                        outranked = True
                        break
                if not outranked:
                    non_outranked_strong.add(j)
            
            # Find best alternatives in weak graph among non-outranked
            best_alternatives = set()
            for j in non_outranked_strong:
                outranked_weak = False
                for i in non_outranked_strong:
                    if i != j and self.weak_outranking[i, j] == 1:
                        outranked_weak = True
                        break
                if not outranked_weak:
                    best_alternatives.add(j)
            
            # Add best alternatives to ranking
            current_rank = sorted([alternatives[i] for i in best_alternatives])
            ranked.extend(current_rank)
            
            # Remove ranked alternatives from remaining
            remaining -= best_alternatives
        
        return ranked
    
    def get_outranking_relations(self) -> Dict[str, List[Tuple[str, str]]]:
        """
        Get all outranking relations
        
        Returns:
            Dictionary with 'strong' and 'weak' relations
        """
        strong_relations = []
        weak_relations = []
        n = len(self.decision_matrix.alternatives)
        names = self.decision_matrix.get_alternative_names()
        
        for i in range(n):
            for j in range(n):
                if i != j:
                    if self.strong_outranking[i, j] == 1:
                        strong_relations.append((names[i], names[j]))
                    elif self.weak_outranking[i, j] == 1:
                        weak_relations.append((names[i], names[j]))
        
        return {
            'strong': strong_relations,
            'weak': weak_relations
        }