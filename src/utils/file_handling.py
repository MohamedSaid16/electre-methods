import json
import pandas as pd
from typing import Dict, Any
import os

def save_results(results: Dict[str, Any], filename: str = "electre_results.json"):
    """Save ELECTRE results to JSON file"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"Results saved to {filename}")
    except Exception as e:
        print(f"Error saving results: {e}")

def load_decision_data(filename: str):
    """Load decision data from JSON file"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def export_to_excel(results: Dict[str, Any], filename: str = "electre_results.xlsx"):
    """Export results to Excel file"""
    try:
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Export matrices as separate sheets
            for matrix_name, matrix_data in results.get('matrices', {}).items():
                if isinstance(matrix_data, list):
                    df = pd.DataFrame(matrix_data)
                    # Shorten sheet name if too long
                    sheet_name = matrix_name[:31]
                    df.to_excel(writer, sheet_name=sheet_name, index=False)
            
            # Export relations
            strong_relations = results.get('strong_relations', [])
            weak_relations = results.get('weak_relations', [])
            dominance_relations = results.get('dominance_relations', [])
            
            all_relations = []
            for rel in strong_relations:
                all_relations.append({'Relation Type': 'Strong', 'From': rel[0], 'To': rel[1]})
            for rel in weak_relations:
                all_relations.append({'Relation Type': 'Weak', 'From': rel[0], 'To': rel[1]})
            for rel in dominance_relations:
                all_relations.append({'Relation Type': 'Dominance', 'From': rel[0], 'To': rel[1]})
            
            if all_relations:
                relations_df = pd.DataFrame(all_relations)
                relations_df.to_excel(writer, sheet_name='Relations', index=False)
            
            # Export ranking or kernel
            if 'ranking' in results:
                ranking_df = pd.DataFrame({'Ranking': results['ranking']})
                ranking_df.to_excel(writer, sheet_name='Ranking', index=False)
            elif 'kernel' in results:
                kernel_df = pd.DataFrame({'Kernel': results['kernel']})
                kernel_df.to_excel(writer, sheet_name='Kernel', index=False)
        
        print(f"Results exported to {filename}")
    except Exception as e:
        print(f"Error exporting to Excel: {e}")