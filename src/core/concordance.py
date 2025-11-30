import numpy as np
from typing import Tuple, List

def calculate_concordance_matrices(decision_matrix: np.ndarray, 
                                 weights: List[float],
                                 criteria_direction: List[str]) -> Tuple[np.ndarray, np.ndarray]:
    """
    Calculate C+ and C= matrices for ELECTRE methods
    
    Args:
        decision_matrix: Normalized decision matrix
        weights: Criteria weights
        criteria_direction: List of 'max' or 'min' for each criterion
    
    Returns:
        Tuple of (C_plus, C_equal) matrices
    """
    n_alternatives = decision_matrix.shape[0]
    n_criteria = decision_matrix.shape[1]
    
    C_plus = np.zeros((n_alternatives, n_alternatives))
    C_equal = np.zeros((n_alternatives, n_alternatives))
    
    for i in range(n_alternatives):
        for j in range(n_alternatives):
            if i == j:
                continue
                
            for k in range(n_criteria):
                if criteria_direction[k] == 'max':
                    # For maximization criteria
                    if decision_matrix[i, k] > decision_matrix[j, k]:
                        C_plus[i, j] += weights[k]
                    elif decision_matrix[i, k] == decision_matrix[j, k]:
                        C_equal[i, j] += weights[k]
                else:
                    # For minimization criteria
                    if decision_matrix[i, k] < decision_matrix[j, k]:
                        C_plus[i, j] += weights[k]
                    elif decision_matrix[i, k] == decision_matrix[j, k]:
                        C_equal[i, j] += weights[k]
    
    return C_plus, C_equal

def calculate_concordance_index(C_plus: np.ndarray, C_equal: np.ndarray) -> np.ndarray:
    """
    Calculate final concordance index C(i,j) = C+ + C=
    
    Args:
        C_plus: Concordance plus matrix
        C_equal: Concordance equal matrix
    
    Returns:
        Concordance index matrix
    """
    return C_plus + C_equal

def check_concordance_condition(C_ij: float, C_ji: float) -> bool:
    """
    Check if P(i,j)+ / P(i,j)- >= 1 (ELECTRE II condition)
    
    Args:
        C_ij: Concordance from i to j
        C_ji: Concordance from j to i
    
    Returns:
        Boolean indicating if condition is satisfied
    """
    return C_ij >= C_ji