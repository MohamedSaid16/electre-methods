import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from typing import List, Tuple, Dict

def plot_outranking_graph(strong_relations: List[Tuple[str, str]], 
                         weak_relations: List[Tuple[str, str]],
                         title: str = "Outranking Graph"):
    """Create a visualization of outranking relations"""
    
    # Check if there are any relations to plot
    if not strong_relations and not weak_relations:
        print("No outranking relations to visualize.")
        return
    
    plt.figure(figsize=(10, 8))
    G = nx.DiGraph()
    
    # Add nodes from all relations
    all_alternatives = set()
    for dom, sub in strong_relations + weak_relations:
        all_alternatives.add(dom)
        all_alternatives.add(sub)
    
    for alt in all_alternatives:
        G.add_node(alt)
    
    # Add edges with different styles for strong and weak
    for dom, sub in strong_relations:
        G.add_edge(dom, sub, weight=2, style='solid', color='red')
    
    for dom, sub in weak_relations:
        G.add_edge(dom, sub, weight=1, style='dashed', color='blue')
    
    # Choose layout
    if len(all_alternatives) > 1:
        pos = nx.spring_layout(G, k=3, iterations=50)
    else:
        pos = {list(all_alternatives)[0]: (0, 0)}
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_color='lightblue', 
                          node_size=1500, alpha=0.7)
    
    # Draw labels
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold')
    
    # Draw edges separately for strong and weak
    strong_edges = [(u, v) for u, v, d in G.edges(data=True) if d['style'] == 'solid']
    weak_edges = [(u, v) for u, v, d in G.edges(data=True) if d['style'] == 'dashed']
    
    if strong_edges:
        nx.draw_networkx_edges(G, pos, edgelist=strong_edges,
                              width=2, alpha=0.7, edge_color='red',
                              arrows=True, arrowsize=20, arrowstyle='->')
    
    if weak_edges:
        nx.draw_networkx_edges(G, pos, edgelist=weak_edges,
                              width=1, alpha=0.5, edge_color='blue', style='dashed',
                              arrows=True, arrowsize=15, arrowstyle='->')
    
    # Add legend
    if strong_edges and weak_edges:
        plt.plot([], [], color='red', linewidth=2, label='Strong Outranking')
        plt.plot([], [], color='blue', linewidth=1, linestyle='--', label='Weak Outranking')
        plt.legend()
    elif strong_edges:
        plt.plot([], [], color='red', linewidth=2, label='Strong Outranking')
        plt.legend()
    elif weak_edges:
        plt.plot([], [], color='blue', linewidth=1, linestyle='--', label='Weak Outranking')
        plt.legend()
    
    plt.title(title, size=14)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def plot_decision_matrix(decision_matrix: np.ndarray, 
                        alternative_names: List[str],
                        criteria_names: List[str]):
    """Visualize the decision matrix as a heatmap"""
    try:
        fig, ax = plt.subplots(figsize=(10, 6))
        
        im = ax.imshow(decision_matrix, cmap='viridis', aspect='auto')
        
        # Set ticks and labels
        ax.set_xticks(np.arange(len(criteria_names)))
        ax.set_yticks(np.arange(len(alternative_names)))
        ax.set_xticklabels(criteria_names)
        ax.set_yticklabels(alternative_names)
        
        # Rotate x labels
        plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
        
        # Add colorbar
        cbar = ax.figure.colorbar(im, ax=ax)
        cbar.ax.set_ylabel("Performance Value", rotation=-90, va="bottom")
        
        # Add values to cells
        for i in range(len(alternative_names)):
            for j in range(len(criteria_names)):
                text = ax.text(j, i, f"{decision_matrix[i, j]:.2f}",
                              ha="center", va="center", color="w")
        
        ax.set_title("Decision Matrix")
        fig.tight_layout()
        plt.show()
    except Exception as e:
        print(f"Error in visualization: {e}")