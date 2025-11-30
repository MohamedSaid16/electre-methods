from typing import List
from .decision_matrix import Alternative, Criterion

def create_sample_alternatives() -> List[Alternative]:
    """Create sample alternatives for testing"""
    return [
        Alternative("Project A", [100, 0.8, 0.9]),
        Alternative("Project B", [120, 0.9, 0.7]),
        Alternative("Project C", [110, 0.7, 0.8])
    ]

def create_sample_criteria() -> List[Criterion]:
    """Create sample criteria for testing"""
    return [
        Criterion("Cost", 0.5, "min"),
        Criterion("Profitability", 0.3, "max"),
        Criterion("Sustainability", 0.2, "max")
    ]