from dataclasses import dataclass
from typing import List, Dict, Any
import numpy as np

@dataclass
class Criterion:
    name: str
    weight: float
    direction: str  # 'max' or 'min'
    
    def __post_init__(self):
        if self.direction not in ['max', 'min']:
            raise ValueError("Direction must be 'max' or 'min'")
        if not (0 <= self.weight <= 1):
            raise ValueError("Weight must be between 0 and 1")

@dataclass
class Alternative:
    name: str
    values: List[float]
    
    def __post_init__(self):
        if not self.name:
            raise ValueError("Alternative must have a name")

class DecisionMatrix:
    def __init__(self, alternatives: List[Alternative], criteria: List[Criterion]):
        self.alternatives = alternatives
        self.criteria = criteria
        self.matrix = self._build_matrix()
        
    def _build_matrix(self) -> np.ndarray:
        """Build the decision matrix from alternatives and criteria"""
        return np.array([alt.values for alt in self.alternatives])
    
    def get_alternative_names(self) -> List[str]:
        return [alt.name for alt in self.alternatives]
    
    def get_criteria_names(self) -> List[str]:
        return [crit.name for crit in self.criteria]
    
    def get_weights(self) -> List[float]:
        return [crit.weight for crit in self.criteria]
    
    def get_directions(self) -> List[str]:
        return [crit.direction for crit in self.criteria]
    
    def validate(self) -> bool:
        """Validate the decision matrix"""
        if len(self.alternatives) == 0:
            raise ValueError("No alternatives provided")
        if len(self.criteria) == 0:
            raise ValueError("No criteria provided")
        
        # Check if all alternatives have same number of values as criteria
        expected_len = len(self.criteria)
        for alt in self.alternatives:
            if len(alt.values) != expected_len:
                raise ValueError(f"Alternative {alt.name} has {len(alt.values)} values, expected {expected_len}")
        
        return True