from typing import Dict, Any, List
import numpy as np

def validate_thresholds(thresholds: Dict[str, float], method: str = 'electre_i') -> bool:
    """
    Validate threshold values for ELECTRE methods
    
    Args:
        thresholds: Dictionary of threshold values
        method: 'electre_i' or 'electre_ii'
    
    Returns:
        Boolean indicating if thresholds are valid
    
    Raises:
        ValueError: If thresholds are invalid
    """
    if method == 'electre_i':
        required = ['concordance', 'discordance']
    else:
        required = ['strong_concordance', 'weak_concordance', 'strong_discordance', 'weak_discordance']
    
    # Check all required thresholds are present
    for req in required:
        if req not in thresholds:
            raise ValueError(f"Missing required threshold: {req}")
    
    # Validate value ranges
    for key, value in thresholds.items():
        if not (0 <= value <= 1):
            raise ValueError(f"Threshold {key} must be between 0 and 1, got {value}")
    
    # For ELECTRE II, check threshold ordering
    if method == 'electre_ii':
        if thresholds['strong_concordance'] < thresholds['weak_concordance']:
            raise ValueError("Strong concordance must be >= weak concordance")
        if thresholds['strong_discordance'] > thresholds['weak_discordance']:
            raise ValueError("Strong discordance must be <= weak discordance")
    
    return True

def validate_decision_matrix(matrix: np.ndarray, weights: List[float]) -> bool:
    """
    Validate decision matrix and weights
    
    Args:
        matrix: Decision matrix
        weights: Criteria weights
    
    Returns:
        Boolean indicating if data is valid
    
    Raises:
        ValueError: If data is invalid
    """
    if matrix.shape[0] == 0 or matrix.shape[1] == 0:
        raise ValueError("Decision matrix cannot be empty")
    
    if len(weights) != matrix.shape[1]:
        raise ValueError("Number of weights must match number of criteria")
    
    if not np.all(np.isfinite(matrix)):
        raise ValueError("Decision matrix contains non-finite values")
    
    if abs(sum(weights) - 1.0) > 1e-10:
        raise ValueError(f"Weights must sum to 1, got {sum(weights)}")
    
    for weight in weights:
        if weight < 0:
            raise ValueError(f"Weights cannot be negative, got {weight}")
    
    return True

def validate_alternatives(alternatives: List[Any]) -> bool:
    """
    Validate alternatives list
    
    Args:
        alternatives: List of alternatives
    
    Returns:
        Boolean indicating if alternatives are valid
    
    Raises:
        ValueError: If alternatives are invalid
    """
    if len(alternatives) == 0:
        raise ValueError("At least one alternative is required")
    
    if len(alternatives) != len(set(alt.name for alt in alternatives)):
        raise ValueError("Alternative names must be unique")
    
    return True

def validate_criteria(criteria: List[Any]) -> bool:
    """
    Validate criteria list
    
    Args:
        criteria: List of criteria
    
    Returns:
        Boolean indicating if criteria are valid
    
    Raises:
        ValueError: If criteria are invalid
    """
    if len(criteria) == 0:
        raise ValueError("At least one criterion is required")
    
    if len(criteria) != len(set(crit.name for crit in criteria)):
        raise ValueError("Criteria names must be unique")
    
    for criterion in criteria:
        if criterion.direction not in ['max', 'min']:
            raise ValueError(f"Criterion direction must be 'max' or 'min', got {criterion.direction}")
        
        if not (0 <= criterion.weight <= 1):
            raise ValueError(f"Criterion weight must be between 0 and 1, got {criterion.weight}")
    
    return True