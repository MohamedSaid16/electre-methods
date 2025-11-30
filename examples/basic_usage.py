"""
Basic usage example for ELECTRE methods
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.models.decision_matrix import DecisionMatrix, Alternative, Criterion
from src.electre_i import ElectreI
from src.electre_ii import ElectreII

def basic_example():
    """Basic example using the sample investment problem"""
    
    # Create decision matrix
    alternatives = [
        Alternative("Project A", [100, 0.8, 0.9]),
        Alternative("Project B", [120, 0.9, 0.7]),
        Alternative("Project C", [110, 0.7, 0.8])
    ]
    
    criteria = [
        Criterion("Cost", 0.5, "min"),
        Criterion("Profitability", 0.3, "max"),
        Criterion("Sustainability", 0.2, "max")
    ]
    
    decision_matrix = DecisionMatrix(alternatives, criteria)
    
    print("=== ELECTRE I Example ===")
    # ELECTRE I
    electre_i = ElectreI(decision_matrix)
    electre_i.calculate_matrices()
    electre_i.determine_outranking(c_threshold=0.75, d_threshold=0.25)
    
    kernel = electre_i.get_kernel()
    relations = electre_i.get_dominance_relations()
    
    print(f"Kernel: {kernel}")
    print(f"Dominance relations: {relations}")
    
    print("\n=== ELECTRE II Example ===")
    # ELECTRE II
    electre_ii = ElectreII(decision_matrix)
    electre_ii.calculate_matrices()
    electre_ii.determine_strong_outranking(sc1=0.75, sd2=0.3)
    electre_ii.determine_weak_outranking(sc3=0.5, sd1=0.5)
    
    ranking = electre_ii.rank_alternatives()
    relations = electre_ii.get_outranking_relations()
    
    print(f"Ranking: {ranking}")
    print(f"Strong relations: {relations['strong']}")
    print(f"Weak relations: {relations['weak']}")

if __name__ == "__main__":
    basic_example()