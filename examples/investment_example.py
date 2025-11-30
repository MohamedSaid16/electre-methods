"""
Investment project selection example
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.models.decision_matrix import DecisionMatrix, Alternative, Criterion

def investment_example():
    """Example with more investment projects"""
    
    alternatives = [
        Alternative("Project Alpha", [80, 0.95, 0.85]),
        Alternative("Project Beta", [150, 0.75, 0.65]),
        Alternative("Project Gamma", [110, 0.85, 0.75]),
        Alternative("Project Delta", [95, 0.90, 0.80]),
        Alternative("Project Epsilon", [130, 0.80, 0.70])
    ]
    
    criteria = [
        Criterion("Initial Cost", 0.4, "min"),
        Criterion("ROI", 0.35, "max"),
        Criterion("Risk Factor", 0.25, "min")
    ]
    
    decision_matrix = DecisionMatrix(alternatives, criteria)
    
    print("Investment Project Selection")
    print("=" * 40)
    
    # Display decision matrix
    print("\nDecision Matrix:")
    for alt in alternatives:
        print(f"{alt.name:15} | Cost: ${alt.values[0]:6.0f} | ROI: {alt.values[1]:4.2f} | Risk: {alt.values[2]:4.2f}")
    
    return decision_matrix

if __name__ == "__main__":
    investment_example()