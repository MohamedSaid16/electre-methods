import pandas as pd
import numpy as np
from typing import List, Tuple

def print_matrix(matrix: np.ndarray, row_names: List[str], col_names: List[str], title: str = "Matrix"):
    """Pretty print a matrix with row and column names"""
    df = pd.DataFrame(matrix, index=row_names, columns=col_names)
    print(f"\n{title}:")
    print(df.round(3))
    print()

def matrix_to_dataframe(matrix: np.ndarray, row_names: List[str], col_names: List[str]) -> pd.DataFrame:
    """Convert numpy matrix to pandas DataFrame"""
    return pd.DataFrame(matrix, index=row_names, columns=col_names)

def print_relations(relations: List[Tuple[str, str]], relation_type: str = "Outranking"):
    """Print outranking relations in a readable format"""
    if not relations:
        print(f"\nNo {relation_type} relations found.")
        return
    
    print(f"\n{relation_type} Relations:")
    for i, (dom, sub) in enumerate(relations, 1):
        print(f"  {i}. {dom} → {sub}")