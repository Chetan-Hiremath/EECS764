from typing import Dict, Set, Iterable
from itertools import product
import verifier

Graph = Dict[int, Set[int]]
Colouring = Dict[int, int]

#Evan
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Evan
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Evan

def check_k(graph: Graph, k) -> bool:

    nodes = list(graph.keys())
    n = len(nodes)
    count = 0
    for combo in product(range(k), repeat=n):
        solution: Colouring = dict(zip(nodes, combo))

        #count += 1
        #if(count %1_000_000 == 0):
            #print(count)

        if verifier.check_solutions_with_caching(graph, solution):
            #print("The following combination works: ", combo)
            #print(count, " total combinations tested.")
            return True, combo

    #print(count, " total combinations tested.")
    return False, None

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
            if verifier.check_solutions_with_caching(graph, colouring):
                combo = tuple(colouring[node] for node in nodes)
                #print("The following combination works: ", combo)
                #print(count, " total combinations tested.")
                return True, combo
            #print(count, " total combinations tested.")
            return False, None

        node = nodes[i]

        #assign colours
        for color in range(k):
            if is_safe(node, color):
                colouring[node] = color

                #count += 1
                #if count % 1_000_000 == 0:
                    #print(count)

                found, combo = backtrack(i + 1) 
                if found:
                    return True, combo

                del colouring[node]

        return False, None

    

    return backtrack(0) 

#Chetan
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Chetan
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Chetan

def backtrack_chetan(graph, nodes, k, solution, index=0) -> bool:
    if index == len(nodes): #The if-statement with 2 lines will check if the number of nodes is index or 0.
        return True #This line returns True if the vertices are colored with the assigned colors.
    u = nodes[index] #This line defines the u variable that selects the next vertex.
    """The for-loop with 6 lines will use the nodes and neighbors to assign the vertices and their respective neighbors/adjacent vertices of the graph."""
    for color in range(k): #This line uses the for-loop to obtain and try the possible colors in the range.
        solution[u] = color #This line assigns a temporary color of the vertex.
        if verifier.check_solutions_chetan(graph, solution): #The if-statement with 3 lines will check if the check_solutions() function finds a valid coloring solution or causes a color conflict.
            if backtrack_chetan(graph, nodes, k, solution, index + 1): #The if-statement with 2 lines will use the recursion of the backtrack() function and color the next vertices.
                return True #This line returns True if the vertices are colored.
        del solution[u] #This line deletes the solution if the color of the vertex is not valid.
    return False #This line returns False if the colors of the vertices don't provide the valid coloring solution.

def check_k_chetan(graph: Graph, k) -> bool:
    nodes = list(graph.keys()) #This line defines the nodes variable that creates the list of graph's vertices or dictionary keys.
    solution = {} #This line defines the solution variable that creates an empty dictionary to store the vertices and their corresponding colors for the solution.
    if backtrack_chetan(graph, nodes, k, solution): #The if-statement with 3 lines will check if the backtrack() function finds a valid coloring by using at most k colors.
        #print("The following coloring works:", solution) #This line prints the solution as a dictionary of keys/vertices and values/colors.
        return True, solution #This line returns True if the valid coloring solution is found.
    return False,None #This line returns False if the valid coloring solution is not found.

def check_k_dsatur_greedy(graph: Graph, k: int) -> bool:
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
            #print("No valid colouring found with", k, "colours.") #This line prints the result if there is no valid coloring.
            #print(count, " total assignments tested.") #This line prints the total number of tested assignments.
            return False, None #This line returns False if there is no coloring solution.

    combo = tuple(colouring[node] for node in nodes) #This line defines the combo variable that makes a tuple of colors of vertices.
    #print("The following combination works: ", combo) #This line prints the tuple of colors of vertices.
    #print(count, " total assignments tested.") #This line prints the total number of tested assignments.
    return True, combo #This line returns True if there is a valid coloring solution.
    
def check_k_dsatur_backtracking(graph: Graph, k: int):
    colouring: Colouring = {} #This line defines the colouring variable that creates an empty dictionary to store the vertices' colors.
    nodes = list(graph.keys()) #This line defines the nodes variable that creates the list of graph's vertices or dictionary keys.
    def saturation(node):
        return len({colouring[v] for v in graph[node] if v in colouring}) #This line returns the numbers of saturation degree or the distinct number of colors that are already used for the vertices.
    def backtrack():
        if len(colouring) == len(nodes): #The if-statement with 2 lines will check if the number of nodes is the number of colors.
            return True #This line returns True if a valid coloring solution is found for the vertices.
        uncoloured = [node for node in nodes if node not in colouring] #This line defines the uncoloured variable that finds the uncolored vertex with the highest saturation degree in a list.
        node = max(uncoloured, key=lambda v: (saturation(v), len(graph[v]))) #This line defines the node variable that selects the node by the saturation degree before it breaks ties with the node's highest degree.
        used_colours = {colouring[v] for v in graph[node] if v in colouring} #This line defines the used_colors variable that finds the colors that are used by the neighbouring vertices.
        for color in range(k): #The for-loop with 6 lines will try the available colors from 0 to k-1 for the selected vertex.
            if color not in used_colours: #The if-statement with 5 lines will check if the current color is not already been assigned to any selected vertex's colored neighbours.
                colouring[node] = color #This line temporarily assigns the unused color to the current vertex.
                if backtrack(): #The if-statement with 2 lines will recursively call the backtrack() function to color the remaining uncoloured vertices.
                    return True #This line returns True if this recursive function successfully finds a valid coloring for the entire graph.
                del colouring[node] #This line deletes the the selected vertex's color assignment if the recursive call fails and allows the algorithm to try another color.
        return False #This line returns False if a valid coloring solution is not found.
    if backtrack(): #The if-statement with 2 lines will recursively call the backtrack() function to start the DSatur process.
        return True, colouring.copy() #This line returns True and a copy of the completed and valid coloring solution.
    return False, None #This line returns False and None if no valid coloring solution exists by using at most k colors.
