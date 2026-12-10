from typing import Dict, Set, Iterable

Graph = Dict[int, Set[int]]
Colouring = Dict[int, int]

def check_solutions(graph: Graph, solution: Colouring) -> bool:

    #doubly nested loop
    for u, neighbors in graph.items():
        for v in neighbors:
            #check if solution is valid
            if solution[u] == solution[v]:
                return False

    return True

def check_solutions_with_caching(graph: Graph, solution: Colouring) -> bool:
    sol = solution
    for u, neighbors in graph.items():
        su = sol[u]
        for v in neighbors:
            if su == sol[v]:
                return False
    return True

def check_solutions_chetan(graph: Graph, solution: Colouring) -> bool:

    """The nested for-loop with 4 lines will check whether the current coloring is valid or not."""
    for u, neighbors in graph.items(): #This line uses the outer loop to visit the vertices and check their neighbors/adjacent vertices in the graph.
        for v in neighbors: #This line uses the inner loop to visit the adjacent vertices in the graph.
            if (v in solution) and (u in solution) and (solution[u] == solution[v]): #The if-statement with 2 lines will check if vertices and their adjacent vertices are included in the solution and have the same colors.
                return False #This line returns False if the colors of these vertices are same.
    return True #This line returns True if the colors of these vertices are not same.
