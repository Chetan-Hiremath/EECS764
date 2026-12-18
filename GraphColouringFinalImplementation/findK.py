from typing import Dict, Set, Iterable
from itertools import product
import findSolution
from itertools import combinations
import random

Graph = Dict[int, Set[int]]
Colouring = Dict[int, int]

#Evan
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Evan
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Evan


def find_k_greedy(graph: Graph) -> int:
    colouring: Colouring = {}
    for node in graph:                                              
        used = {colouring[nbr] for nbr in graph[node] if nbr in colouring}
        color = 0
        while color in used:                                       
            color += 1
        colouring[node] = color                                    
    return max(colouring.values()) + 1, colouring


def find_k_decrement_greedy(graph: Graph):

    #get baseline off greedy algorithm
    k, combo = find_k_greedy(graph)   

    while k > 1:
        found, candidate = findSolution.check_k_dsatur_greedy(graph, k - 1)
        if not found:
            return k, combo
        k -= 1
        combo = candidate
    return k, combo

def find_k_binary_greedy(graph: Graph):
    hi, hi_combo = find_k_greedy(graph) 

    lo = 1  
    while lo < hi:
        mid = (lo + hi) // 2
        #found, combo = findSolution.check_k_dsatur(graph, mid)
        found, combo = findSolution.check_k_dsatur_greedy(graph, mid)
        if found:
            hi = mid
            hi_combo = combo
        else:
            lo = mid + 1
    return hi, hi_combo

def find_k_decrement(graph: Graph):

    #get baseline off greedy algorithm
    k, combo = find_k_decrement_greedy(graph)   

    while k > 1:
        found, candidate = findSolution.check_k_dsatur_backtracking(graph, k - 1)
        if not found:
            return k, combo
        k -= 1
        combo = candidate
    return k, combo

def find_k_binary(graph: Graph):
    hi, hi_combo = find_k_binary_greedy(graph) 

    lo = 1  
    while lo < hi:
        mid = (lo + hi) // 2
        #found, combo = findSolution.check_k_dsatur(graph, mid)
        found, combo = findSolution.check_k_dsatur_backtracking(graph, mid)
        if found:
            hi = mid
            hi_combo = combo
        else:
            lo = mid + 1
    return hi, hi_combo



#Andy
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Andy
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Andy



'''
Finds non-adjacent pair of nodes
Select pairs of nodes with the most common neighbors
'''
def find_non_adjacent_pair(graph):
    nodes = list(graph.keys())

    best_pair = None
    best_score = -1

    for u, v in combinations(nodes, 2):
        if v not in graph[u]:
            common = graph[u] & graph[v]

            score = len(common)

            if score > best_score:
                best_score = score
                best_pair = (u, v)

    return best_pair

# Merge 2 non-adj nodes together, combining their edges
def merge(graph, u, v):
    merged_pair = u | v
    
    merged_neighbors = (graph[u] | graph[v]) - {u, v}
    
    merged_graph = {
        node: (neighbors - {u, v}) | ({merged_pair} if (u in neighbors or v in neighbors) else set())
        for node, neighbors in graph.items()
        if node not in (u, v)
    }

    merged_graph[merged_pair] = merged_neighbors
    return merged_graph

'''
Heuristic approximation to find a lower bound
'''
def greedy_clique_lower_bound(graph):

    clique = set()
    vertices = set(graph.keys())
    while vertices:
        best_nodes = max(vertices, key=lambda node: len(graph[node].intersection(vertices)))
        clique.add(best_nodes)
        vertices.intersection_update(graph[best_nodes])
    return len(clique)

'''
Zykov's Algorithm
Attempts to find the chromatic number or the smallest k needed to color the graph
Recursively finds a pair of non-adj nodes until the graph ends up as a complete graph
2 cases:
Merge: The non-adj node pair are the same color
Add Edge: The non-adj node pair are different color
'''
def zykov_coloring_starter(graph, best_k, coloring):
    def backtrack(graph):
        nonlocal best_k, coloring
        lower_bound = greedy_clique_lower_bound(graph)

        # Pruning if current state does not improve k
        if lower_bound >= best_k:
            return

        pair = find_non_adjacent_pair(graph)

        # Pair is not found, graph should be a clique (complete graph)
        if pair is None:
            best_k = len(graph)
            coloring = {}
            for color_id, super_node in enumerate(graph.keys()):
                for original_vertex in super_node:
                    coloring[original_vertex] = color_id
            return

        u, v = pair
        # Case 1 Merge: Force nodes, u and v to be the same color
        merged_graph = merge(graph, u, v)
        backtrack(merged_graph)

        # Case 2 Add Edge: Force nodes, u and v to be the different color
        # Does not run if it doesn't improve k
        edge_graph = {node: set(neighbors) for node, neighbors in graph.items()}
        edge_graph[u].add(v)
        edge_graph[v].add(u)
        backtrack(edge_graph)

    backtrack(graph)

    return best_k, coloring


# Start function for the algorithm
def zykov_coloring(graph):
    # Map each vertex to a frozenset of original vertices it represents after merges
    # Frozenset, immutable, hashable version of set()
    initial_graph = {frozenset([v]): set() for v in graph}
    for u, neighbors in graph.items():
        u_node = frozenset([u])
        for v in neighbors:
            initial_graph[u_node].add(frozenset([v]))

    best_k = float("inf")
    coloring = None

    return zykov_coloring_starter(initial_graph, best_k, coloring)
