"""
Candidate selection example using ELECTRE methods
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.models.decision_matrix import DecisionMatrix, Alternative, Criterion
from src.electre_i import ElectreI
from src.electre_ii import ElectreII
from src.utils.visualization import plot_outranking_graph

def candidate_selection_example():
    """Candidate selection example from the PDF"""
    
    print("CANDIDATE SELECTION EXAMPLE")
    print("=" * 50)
    
    # Create decision matrix from PDF data (page 21)
    alternatives = [
        Alternative("Candidate A", [3, 4, 5]),
        Alternative("Candidate B", [4, 3, 4]),
        Alternative("Candidate C", [2, 5, 3])
    ]
    
    criteria = [
        Criterion("Experience", 0.4, "max"),
        Criterion("Education", 0.35, "max"),
        Criterion("Communication", 0.25, "max")
    ]
    
    decision_matrix = DecisionMatrix(alternatives, criteria)
    
    # Display the decision matrix
    print("\nDecision Matrix:")
    print("Candidate     | Experience | Education | Communication")
    print("-" * 55)
    for alt in alternatives:
        print(f"{alt.name:12} | {alt.values[0]:9} | {alt.values[1]:8} | {alt.values[2]:12}")
    
    print("\nCriteria Weights:")
    for crit in criteria:
        print(f"  {crit.name}: {crit.weight}")
    
    # Run ELECTRE I
    print("\n" + "="*30)
    print("ELECTRE I - Selection")
    print("="*30)
    
    electre_i = ElectreI(decision_matrix)
    electre_i.calculate_matrices()
    electre_i.determine_outranking(c_threshold=0.6, d_threshold=0.4)
    
    kernel = electre_i.get_kernel()
    relations = electre_i.get_dominance_relations()
    
    print(f"Kernel (best candidates): {kernel}")
    print("Dominance relations:")
    for dom, sub in relations:
        print(f"  {dom} → {sub}")
    
    # Run ELECTRE II
    print("\n" + "="*30)
    print("ELECTRE II - Ranking")
    print("="*30)
    
    electre_ii = ElectreII(decision_matrix)
    electre_ii.calculate_matrices()
    electre_ii.determine_strong_outranking(sc1=0.7, sd2=0.3)
    electre_ii.determine_weak_outranking(sc3=0.5, sd1=0.5)
    
    ranking = electre_ii.rank_alternatives()
    relations = electre_ii.get_outranking_relations()
    
    print(f"Final Ranking: {ranking}")
    print("\nStrong outranking relations:")
    for dom, sub in relations['strong']:
        print(f"  {dom} → {sub}")
    
    print("\nWeak outranking relations:")
    for dom, sub in relations['weak']:
        print(f"  {dom} → {sub}")
    
    # Show visualization
    if input("\nShow outranking graph? (y/n): ").lower() == 'y':
        plot_outranking_graph(relations['strong'], relations['weak'], 
                            "Candidate Selection - Outranking Graph")
    
    return decision_matrix

def analyze_sensitivity():
    """Analyze sensitivity to threshold changes"""
    print("\nSENSITIVITY ANALYSIS")
    print("=" * 30)
    
    decision_matrix = candidate_selection_example()
    electre_ii = ElectreII(decision_matrix)
    electre_ii.calculate_matrices()
    
    # Test different threshold combinations
    threshold_combinations = [
        (0.8, 0.6, 0.4, 0.2),  # Strict
        (0.7, 0.5, 0.5, 0.3),  # Moderate
        (0.6, 0.4, 0.6, 0.4),  # Lenient
    ]
    
    for sc1, sc3, sd1, sd2 in threshold_combinations:
        electre_ii.determine_strong_outranking(sc1, sd2)
        electre_ii.determine_weak_outranking(sc3, sd1)
        ranking = electre_ii.rank_alternatives()
        
        print(f"\nThresholds: sc1={sc1}, sc3={sc3}, sd1={sd1}, sd2={sd2}")
        print(f"Ranking: {ranking}")

if __name__ == "__main__":
    candidate_selection_example()
    
    if input("\nRun sensitivity analysis? (y/n): ").lower() == 'y':
        analyze_sensitivity()