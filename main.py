import numpy as np
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.electre_i import ElectreI
from src.electre_ii import ElectreII
from src.models.decision_matrix import DecisionMatrix, Alternative, Criterion
from src.utils.matrix_operations import print_matrix, print_relations
from src.utils.visualization import plot_outranking_graph, plot_decision_matrix
from src.utils.file_handling import save_results, export_to_excel
import config

def create_sample_problem() -> DecisionMatrix:
    """Create the sample investment problem from the TP"""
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
    
    return DecisionMatrix(alternatives, criteria)

def run_electre_i_interactive():
    """Run ELECTRE I with interactive input"""
    print("\n" + "="*50)
    print("ELECTRE I - Alternative Selection")
    print("="*50)
    
    # Use sample data or allow custom input
    use_sample = input("Use sample data? (y/n): ").lower().strip() == 'y'
    
    if use_sample:
        decision_matrix = create_sample_problem()
    else:
        decision_matrix = get_custom_input()
    
    # Display the decision matrix
    print("\nDecision Matrix:")
    print_matrix(decision_matrix.matrix, 
                decision_matrix.get_alternative_names(),
                decision_matrix.get_criteria_names())
    
    # Create ELECTRE I instance
    electre_i = ElectreI(decision_matrix)
    
    # Calculate matrices
    print("Calculating concordance and discordance matrices...")
    C, D = electre_i.calculate_matrices()
    
    print_matrix(C, decision_matrix.get_alternative_names(),
                decision_matrix.get_alternative_names(), "Concordance Matrix")
    
    # Get thresholds from user
    print("Enter thresholds for ELECTRE I:")
    c_threshold = float(input("Concordance threshold (default 0.75): ") or 0.75)
    d_threshold = float(input("Discordance threshold (default 0.25): ") or 0.25)
    
    # Determine outranking
    outranking = electre_i.determine_outranking(c_threshold, d_threshold)
    print_matrix(outranking, decision_matrix.get_alternative_names(),
                decision_matrix.get_alternative_names(), "Outranking Matrix")
    
    # Get results
    kernel = electre_i.get_kernel()
    relations = electre_i.get_dominance_relations()
    
    print("\nRESULTS:")
    print(f"Kernel (non-dominated alternatives): {kernel}")
    print_relations(relations, "Dominance")
    
    # Visualization
    if input("\nShow visualization? (y/n): ").lower() == 'y':
        plot_decision_matrix(decision_matrix.matrix,
                           decision_matrix.get_alternative_names(),
                           decision_matrix.get_criteria_names())
        
        # Convert relations for plotting
        strong_relations = relations
        weak_relations = []  # ELECTRE I doesn't have weak relations
        plot_outranking_graph(strong_relations, weak_relations, "ELECTRE I - Outranking Graph")
    
    # Save results
    if input("\nSave results to file? (y/n): ").lower() == 'y':
        results = {
            'method': 'ELECTRE I',
            'kernel': kernel,
            'dominance_relations': relations,
            'thresholds': {
                'concordance': c_threshold,
                'discordance': d_threshold
            },
            'matrices': {
                'concordance': C.tolist(),
                'discordance': D.tolist(),
                'outranking': outranking.tolist()
            }
        }
        save_results(results, "electre_i_results.json")
        export_to_excel(results, "electre_i_results.xlsx")

def run_electre_ii_interactive():
    """Run ELECTRE II with interactive input"""
    print("\n" + "="*50)
    print("ELECTRE II - Alternative Ranking")
    print("="*50)
    
    # Use sample data or allow custom input
    use_sample = input("Use sample data? (y/n): ").lower().strip() == 'y'
    
    if use_sample:
        decision_matrix = create_sample_problem()
    else:
        decision_matrix = get_custom_input()
    
    # Display the decision matrix
    print("\nDecision Matrix:")
    print_matrix(decision_matrix.matrix, 
                decision_matrix.get_alternative_names(),
                decision_matrix.get_criteria_names())
    
    # Create ELECTRE II instance
    electre_ii = ElectreII(decision_matrix)
    
    # Calculate matrices
    print("Calculating concordance and discordance matrices...")
    C, D = electre_ii.calculate_matrices()
    
    print_matrix(C, decision_matrix.get_alternative_names(),
                decision_matrix.get_alternative_names(), "Concordance Matrix")
    
    # Get thresholds from user
    print("Enter thresholds for ELECTRE II:")
    sc1 = float(input("Strong concordance threshold (default 0.75): ") or 0.75)
    sc3 = float(input("Weak concordance threshold (default 0.50): ") or 0.50)
    sd1 = float(input("Weak discordance threshold (default 0.50): ") or 0.50)
    sd2 = float(input("Strong discordance threshold (default 0.30): ") or 0.30)
    
    # Determine outranking relations
    strong_outranking = electre_ii.determine_strong_outranking(sc1, sd2)
    weak_outranking = electre_ii.determine_weak_outranking(sc3, sd1)
    
    print_matrix(strong_outranking, decision_matrix.get_alternative_names(),
                decision_matrix.get_alternative_names(), "Strong Outranking Matrix")
    print_matrix(weak_outranking, decision_matrix.get_alternative_names(),
                decision_matrix.get_alternative_names(), "Weak Outranking Matrix")
    
    # Get ranking and relations
    ranking = electre_ii.rank_alternatives()
    relations = electre_ii.get_outranking_relations()
    
    print("\nRESULTS:")
    print(f"Final Ranking (best first): {ranking}")
    print_relations(relations['strong'], "Strong Outranking")
    print_relations(relations['weak'], "Weak Outranking")
    
    # Visualization
    if input("\nShow visualization? (y/n): ").lower() == 'y':
        plot_decision_matrix(decision_matrix.matrix,
                           decision_matrix.get_alternative_names(),
                           decision_matrix.get_criteria_names())
        plot_outranking_graph(relations['strong'], relations['weak'], "ELECTRE II - Outranking Graph")
    
    # Save results
    if input("\nSave results to file? (y/n): ").lower() == 'y':
        results = {
            'method': 'ELECTRE II',
            'ranking': ranking,
            'strong_relations': relations['strong'],
            'weak_relations': relations['weak'],
            'thresholds': {
                'strong_concordance': sc1,
                'weak_concordance': sc3,
                'strong_discordance': sd2,
                'weak_discordance': sd1
            },
            'matrices': {
                'concordance': C.tolist(),
                'discordance': D.tolist(),
                'strong_outranking': strong_outranking.tolist(),
                'weak_outranking': weak_outranking.tolist()
            }
        }
        save_results(results, "electre_ii_results.json")
        export_to_excel(results, "electre_ii_results.xlsx")

def get_custom_input() -> DecisionMatrix:
    """Get custom decision matrix input from user"""
    print("\nEnter custom decision data:")
    
    # Get alternatives
    alternatives = []
    n_alternatives = int(input("Number of alternatives: "))
    for i in range(n_alternatives):
        name = input(f"Name of alternative {i+1}: ")
        alternatives.append(Alternative(name, []))
    
    # Get criteria
    criteria = []
    n_criteria = int(input("Number of criteria: "))
    for i in range(n_criteria):
        name = input(f"Name of criterion {i+1}: ")
        weight = float(input(f"Weight for {name} (0-1): "))
        direction = input(f"Direction for {name} (max/min): ").lower()
        criteria.append(Criterion(name, weight, direction))
    
    # Get performance values
    print("\nEnter performance values:")
    for i, alt in enumerate(alternatives):
        print(f"\nAlternative: {alt.name}")
        for j, crit in enumerate(criteria):
            value = float(input(f"  {crit.name}: "))
            alt.values.append(value)
    
    return DecisionMatrix(alternatives, criteria)

def main():
    """Main application entry point"""
    print("="*60)
    print("ELECTRE Methods Implementation")
    print("Multi-Criteria Decision Making System")
    print("="*60)
    
    while True:
        print("\nChoose an option:")
        print("1. ELECTRE I - Alternative Selection")
        print("2. ELECTRE II - Alternative Ranking")
        print("3. Compare Both Methods")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            run_electre_i_interactive()
        elif choice == "2":
            run_electre_ii_interactive()
        elif choice == "3":
            run_comparison()
        elif choice == "4":
            print("Thank you for using ELECTRE Methods!")
            break
        else:
            print("Invalid choice. Please try again.")

def run_comparison():
    """Compare ELECTRE I and II results"""
    print("\n" + "="*50)
    print("COMPARISON: ELECTRE I vs ELECTRE II")
    print("="*50)
    
    decision_matrix = create_sample_problem()
    
    # Run ELECTRE I
    electre_i = ElectreI(decision_matrix)
    electre_i.calculate_matrices()
    electre_i.determine_outranking()
    kernel = electre_i.get_kernel()
    relations_i = electre_i.get_dominance_relations()
    
    # Run ELECTRE II
    electre_ii = ElectreII(decision_matrix)
    electre_ii.calculate_matrices()
    electre_ii.determine_strong_outranking()
    electre_ii.determine_weak_outranking()
    ranking = electre_ii.rank_alternatives()
    relations_ii = electre_ii.get_outranking_relations()
    
    print("\nCOMPARISON RESULTS:")
    print(f"ELECTRE I - Kernel: {kernel}")
    print(f"ELECTRE II - Ranking: {ranking}")
    print(f"ELECTRE I - Dominance relations: {len(relations_i)}")
    print(f"ELECTRE II - Strong relations: {len(relations_ii['strong'])}")
    print(f"ELECTRE II - Weak relations: {len(relations_ii['weak'])}")

if __name__ == "__main__":
    main()