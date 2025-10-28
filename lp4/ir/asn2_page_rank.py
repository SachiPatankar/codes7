import re
import math
from collections import Counter

def pagerank(graph: dict[str, list[str]], d: float = 0.85, iterations: int = 100) -> dict[str, float]:
    """
    Calculates the PageRank for a directed graph.

    Args:
        graph: The graph as an adjacency list (e.g., {'A': ['B', 'C'], 'B': ['A'], 'C': []})
               All nodes MUST be present as keys, even if they have no outgoing links (e.g., 'C': []).
        d: The damping factor (probability of following a link).
        iterations: The number of iterations to run the algorithm.

    Returns:
        A dictionary mapping each node to its PageRank score.
    """
    
    num_nodes = len(graph)
    
    # Handle case of an empty graph
    if num_nodes == 0:
        return {}

    # 1. Initialize PageRank scores for all nodes
    # Each node starts with an equal share of the rank.
    ranks = {node: 1.0 / num_nodes for node in graph}
    
    # Pre-calculate the "random jump" contribution, which is constant.
    random_jump_contrib = (1.0 - d) / num_nodes

    for _ in range(iterations):
        new_ranks = {}
        
        # This will hold the "leaked" PageRank from dangling nodes (nodes with no outgoing links)
        dangling_rank_sum = 0.0

        # --- Pass 1: Calculate contributions from links ---
        
        # Initialize new ranks with the random jump probability
        for node in graph:
            new_ranks[node] = random_jump_contrib

        # Calculate the rank contribution from each node's outgoing links
        for node_i, out_links in graph.items():
            num_out_links = len(out_links)
            
            if num_out_links > 0:
                # This node is not dangling. Distribute its rank to its neighbors.
                contribution = d * (ranks[node_i] / num_out_links)
                for node_j in out_links:
                    new_ranks[node_j] += contribution
            else:
                # This is a dangling node. Add its rank to the sum to be redistributed.
                dangling_rank_sum += d * ranks[node_i]

        # --- Pass 2: Redistribute the dangling node rank ---
        
        # The total rank from all dangling nodes is redistributed equally
        # among ALL nodes in the graph.
        if dangling_rank_sum > 0:
            dangling_contribution = dangling_rank_sum / num_nodes
            for node in graph:
                new_ranks[node] += dangling_contribution
        
        # --- Convergence Check (Optional but good practice) ---
        # We can stop early if the ranks are no longer changing significantly
        total_change = sum(abs(new_ranks[node] - ranks[node]) for node in graph)
        if total_change < 1e-6: # A small threshold
            ranks = new_ranks
            break # Stop iterating

        ranks = new_ranks

    return ranks

# --- Example Usage ---
if __name__ == "__main__":
    
    # A simple graph.
    # 'A' links to 'B' and 'C'
    # 'B' links to 'C'
    # 'C' links to 'A'
    # 'D' links to 'C'
    # 'E' is a dangling node (no outgoing links)
    
    web_graph = {
        'A': ['B', 'C'],
        'B': ['C'],
        'C': ['A'],
        'D': ['C'],
        'E': []  # 'E' is a dangling node
    }
    
    print("--- PageRank Algorithm Example ---")
    print(f"Graph nodes: {list(web_graph.keys())}")
    print("Calculating PageRank...")
    
    rank_scores = pagerank(web_graph, d=0.85, iterations=100)
    
    print("\n--- Final PageRank Scores (Sorted) ---")
    
    # Sort by rank, descending, for easy viewing
    sorted_ranks = sorted(rank_scores.items(), key=lambda item: item[1], reverse=True)
    
    total_rank = 0.0
    for node, rank in sorted_ranks:
        print(f"Node {node}: {rank:.4f}")
        total_rank += rank
        
    print("-" * 30)
    # The sum of all ranks should always be 1.0
    print(f"Total Rank Sum: {total_rank:.4f}")

    # Example 2: A simple sink
    # A -> B, B -> B
    # A will give all its rank to B, B will keep it.
    
    sink_graph = {
        'A': ['B'],
        'B': ['B']
    }
    
    print("\n--- Example 2: Sink Graph ---")
    sink_ranks = pagerank(sink_graph, d=0.85, iterations=100)
    sorted_sink_ranks = sorted(sink_ranks.items(), key=lambda item: item[1], reverse=True)

    for node, rank in sorted_sink_ranks:
        print(f"Node {node}: {rank:.4f}")
