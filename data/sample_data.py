"""
Sample datasets for testing ELECTRE methods
"""
import json
from typing import Dict, List, Any
from src.models.decision_matrix import DecisionMatrix, Alternative, Criterion

def get_investment_problem() -> DecisionMatrix:
    """Get the sample investment problem from TP"""
    alternatives = [
        Alternative("Project A", [100, 0.8, 0.9]),
        Alternative("Project B", [120, 0.9, 0.7]),
        Alternative("Project C", [110, 0.7, 0.8]),
        Alternative("Project D", [90, 0.85, 0.85]),
        Alternative("Project E", [130, 0.95, 0.6])
    ]
    
    criteria = [
        Criterion("Cost", 0.5, "min"),
        Criterion("Profitability", 0.3, "max"),
        Criterion("Sustainability", 0.2, "max")
    ]
    
    return DecisionMatrix(alternatives, criteria)

def get_candidate_selection_problem() -> DecisionMatrix:
    """Get candidate selection problem (from page 21 of PDF)"""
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
    
    return DecisionMatrix(alternatives, criteria)

def get_car_selection_problem() -> DecisionMatrix:
    """Car selection example problem"""
    alternatives = [
        Alternative("Toyota", [25000, 35, 8, 4.5]),
        Alternative("Honda", [27000, 32, 9, 4.7]),
        Alternative("Ford", [23000, 28, 7, 4.2]),
        Alternative("BMW", [45000, 25, 9.5, 4.9]),
        Alternative("Hyundai", [22000, 38, 6.5, 4.0])
    ]
    
    criteria = [
        Criterion("Price", 0.3, "min"),
        Criterion("Fuel Efficiency", 0.25, "max"),
        Criterion("Comfort", 0.25, "max"),
        Criterion("Safety", 0.2, "max")
    ]
    
    return DecisionMatrix(alternatives, criteria)

def get_sample_datasets() -> Dict[str, DecisionMatrix]:
    """Get all sample datasets"""
    return {
        "investment": get_investment_problem(),
        "candidates": get_candidate_selection_problem(),
        "cars": get_car_selection_problem()
    }

def save_sample_data(filename: str = "sample_data.json"):
    """Save sample data to JSON file"""
    datasets = {}
    
    # Investment problem
    investment = get_investment_problem()
    datasets['investment'] = {
        'alternatives': [{'name': alt.name, 'values': alt.values} for alt in investment.alternatives],
        'criteria': [{'name': crit.name, 'weight': crit.weight, 'direction': crit.direction} 
                    for crit in investment.criteria]
    }
    
    # Candidate problem  
    candidates = get_candidate_selection_problem()
    datasets['candidates'] = {
        'alternatives': [{'name': alt.name, 'values': alt.values} for alt in candidates.alternatives],
        'criteria': [{'name': crit.name, 'weight': crit.weight, 'direction': crit.direction} 
                    for crit in candidates.criteria]
    }
    
    # Car problem
    cars = get_car_selection_problem()
    datasets['cars'] = {
        'alternatives': [{'name': alt.name, 'values': alt.values} for alt in cars.alternatives],
        'criteria': [{'name': crit.name, 'weight': crit.weight, 'direction': crit.direction} 
                    for crit in cars.criteria]
    }
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(datasets, f, indent=2, ensure_ascii=False)
    
    print(f"Sample data saved to {filename}")

if __name__ == "__main__":
    save_sample_data()