import numpy as np
from typing import List, Dict

def calculate_discordance_matrix(decision_matrix: np.ndarray,
                               criteria_direction: List[str]) -> np.ndarray:
    """
    Calculate discordance matrix for ELECTRE methods
    
    Args:
        decision_matrix: Normalized decision matrix
        criteria_direction: List of 'max' or 'min' for each criterion
    
    Returns:
        Discordance matrix
    """
    n_alternatives = decision_matrix.shape[0]
    n_criteria = decision_matrix.shape[1]
    
    # First, find the range for each criterion
    ranges = []
    for k in range(n_criteria):
        criterion_values = decision_matrix[:, k]
        ranges.append(np.max(criterion_values) - np.min(criterion_values))
    
    D = np.zeros((n_alternatives, n_alternatives, n_criteria))
    
    for i in range(n_alternatives):
        for j in range(n_alternatives):
            if i == j:
                continue
                
            for k in range(n_criteria):
                if criteria_direction[k] == 'max':
                    # For maximization criteria, discordance when j is much better than i
                    if decision_matrix[j, k] > decision_matrix[i, k]:
                        D[i, j, k] = (decision_matrix[j, k] - decision_matrix[i, k]) / ranges[k]
                    else:
                        D[i, j, k] = 0
                else:
                    # For minimization criteria, discordance when j is much better than i
                    if decision_matrix[j, k] < decision_matrix[i, k]:
                        D[i, j, k] = (decision_matrix[i, k] - decision_matrix[j, k]) / ranges[k]
                    else:
                        D[i, j, k] = 0
    
    return D

def get_max_discordance(discordance_matrix: np.ndarray, i: int, j: int) -> float:
    """
    Get maximum discordance value for pair (i,j) across all criteria
    
    Args:
        discordance_matrix: 3D discordance matrix
        i: Alternative i index
        j: Alternative j index
    
    Returns:
        Maximum discordance value
    """
    return np.max(discordance_matrix[i, j, :])