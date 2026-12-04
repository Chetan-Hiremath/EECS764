from typing import Dict, Set, Iterable #This line imports Dict, Set, and Iterable type hints from the typing library.
from itertools import product #This line imports the product function from the itertools library.
import verifier #This line imports the function from the verifier file.

Graph = Dict[int, Set[int]] #This line defines the Graph type alias that describes a graph as a dictionary of integer vertices and sets of integer neighbors. 
Colouring = Dict[int, int] #This line defines the Colouring type alias that describes the graph coloring as a dictionary of integer vertices and their integer colors.

def backtrack(graph, nodes, k, solution, index=0) -> bool:
    if index == len(nodes): #The if-statement with 2 lines will check if the number of nodes is index or 0.
        return True #This line returns True if the vertices are colored with the assigned colors.
    u = nodes[index] #This line defines the u variable that selects the next vertex.
    """The for-loop with 6 lines will use the nodes and neighbors to assign the vertices and their respective neighbors/adjacent vertices of the graph."""
    for color in range(k): #This line uses the for-loop to obtain and try the possible colors in the range.
        solution[u] = color #This line assigns a temporary color of the vertex.
        if verifier.check_solutions(graph, solution): #The if-statement with 3 lines will check if the check_solutions() function finds a valid coloring solution or causes a color conflict.
            if backtrack(graph, nodes, k, solution, index + 1): #The if-statement with 2 lines will use the recursion of the backtrack() function and color the next vertices.
                return True #This line returns True if the vertices are colored.
        del solution[u] #This line deletes the solution if the color of the vertex is not valid.
    return False #This line returns False if the colors of the vertices don't provide the valid coloring solution.

def check_k(graph: Graph, k) -> bool:
    nodes = list(graph.keys()) #This line defines the nodes variable that creates the list of graph's vertices or dictionary keys.
    solution = {} #This line defines the solution variable that creates an empty dictionary to store the vertices and their corresponding colors for the solution.
    if backtrack(graph, nodes, k, solution): #The if-statement with 3 lines will check if the backtrack() function finds a valid coloring by using at most k colors.
        print("The following coloring works:", solution) #This line prints the solution as a dictionary of keys/vertices and values/colors.
        return True #This line returns True if the valid coloring solution is found.
    return False #This line returns False if the valid coloring solution is not found.
    
def check_k2(graph: Graph, k) -> bool:
    nodes = list(graph.keys())
    n = len(nodes)
    count = 0
    for combo in product(range(k), repeat=n):
        solution: Colouring = dict(zip(nodes, combo))
        count += 1
        if(count %1_000_000 == 0):
            print(count)
        if verifier.check_solutions_with_caching(graph, solution):
            print("The following combination works: ", combo)
            print(count, "total combinations tested.")
            return True
    print(count, "total combinations tested.")
    return False

def check_k_backtrack(graph: Graph, k: int) -> bool:
    nodes = list(graph.keys())
    n = len(nodes)
    count = 0
    colouring: Colouring = {}
    #helper function to check if the node has any immedite conflicts by being assigned a specific colour
    def is_safe(node: int, color: int) -> bool:
        for v in graph[node]:
            if colouring.get(v) == color:
                return False
        return True
    #recursive function to check the tree
    def backtrack(i: int) -> bool:
        nonlocal count
        #base case for if every node has been assigned a colour
        if i == n:
            if verifier.check_solutions(graph, colouring):
                combo = tuple(colouring[node] for node in nodes)
                print("The following combination works: ", combo)
                print(count, "total combinations tested.")
                return True
            print(count, "total combinations tested.")
            return False
        node = nodes[i]
        #assign colours
        for color in range(k):
            if is_safe(node, color):
                colouring[node] = color
                count += 1
                if count % 1_000_000 == 0:
                    print(count)
                if backtrack(i + 1):
                    return True
                del colouring[node]
        return False
    return backtrack(0)
    
def check_k_dsatur(graph: Graph, k: int) -> bool:
    colouring: Colouring = {} #This line defines the colouring variable that creates an empty dictionary to store the vertices' colors.
    nodes = list(graph.keys()) #This line defines the nodes variable that creates the list of graph's vertices or dictionary keys.
    count = 0 #This line defines the count variable that sets it to 0.
    while len(colouring) < len(nodes): #This line uses the while-loop to check if the number of colors is less than the number of nodes/vertices.
        uncoloured = [node for node in nodes if node not in colouring] #This line defines the uncoloured variable that finds the uncolored vertex with the highest saturation degree.
        def saturation(node):
            return len({colouring[v] for v in graph[node] if v in colouring}) #This line returns the numbers of saturation degree or the distinct number of colors that are already used for the vertices.
        node = max(uncoloured, key=lambda v: (saturation(v), len(graph[v]))) #This line defines the node variable that selects the node by the saturation degree before the node degree.
        used_colours = {colouring[v] for v in graph[node] if v in colouring} #This line defines the used_colors variable that finds the colors that are used by the neighbouring vertices.
        for color in range(k): #The for-loop with 9 lines will assign the smallest colors that are available for the vertices.
            if color not in used_colours: #The if-statement with 4 lines will check if the color is unused.
                colouring[node] = color #This line will assign the unused color to the current vertex.
                count += 1 #This line increases the count by 1.
                break #This line breaks the for-loop.
        else:
            print("No valid colouring found with", k, "colours.") #This line prints the result if there is no valid coloring.
            print(count, " total assignments tested.") #This line prints the total number of tested assignments.
            return False #This line returns False if there is no coloring solution.

    combo = tuple(colouring[node] for node in nodes) #This line defines the combo variable that makes a tuple of colors of vertices.
    print("The following combination works: ", combo) #This line prints the tuple of colors of vertices.
    print(count, " total assignments tested.") #This line prints the total number of tested assignments.
    return True #This line returns True if there is a valid coloring solution.
