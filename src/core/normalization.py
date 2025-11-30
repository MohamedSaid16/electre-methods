import numpy as np
from typing import List

def normalize_decision_matrix(decision_matrix: np.ndarray,
                           criteria_direction: List[str]) -> np.ndarray:
    """
    Normalize decision matrix using min-max normalization
    
    Args:
        decision_matrix: Original decision matrix
        criteria_direction: List of 'max' or 'min' for each criterion
    
    Returns:
        Normalized decision matrix
    """
    normalized_matrix = np.zeros_like(decision_matrix, dtype=float)
    
    for k in range(decision_matrix.shape[1]):
        criterion_values = decision_matrix[:, k]
        min_val = np.min(criterion_values)
        max_val = np.max(criterion_values)
        
        if criteria_direction[k] == 'max':
            # For maximization: normalize to [0,1]
            if max_val - min_val > 0:
                normalized_matrix[:, k] = (criterion_values - min_val) / (max_val - min_val)
            else:
                normalized_matrix[:, k] = 1.0
        else:
            # For minimization: normalize and invert so higher is better
            if max_val - min_val > 0:
                normalized_matrix[:, k] = (max_val - criterion_values) / (max_val - min_val)
            else:
                normalized_matrix[:, k] = 1.0
    
    return normalized_matrix

def apply_weights(normalized_matrix: np.ndarray, weights: List[float]) -> np.ndarray:
    """
    Apply weights to normalized decision matrix
    
    Args:
        normalized_matrix: Normalized decision matrix
        weights: Criteria weights
    
    Returns:
        Weighted normalized matrix
    """
    return normalized_matrix * np.array(weights)