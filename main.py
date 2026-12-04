import random, time #This line imports the random and time libraries.
from typing import Dict, Set, Iterable #This line imports Dict, Set, and Iterable type hints from the typing library.
import findSolution #This line imports the function from the findSolution file.


Graph = Dict[int, Set[int]] #This line defines the Graph type alias that describes a graph as a dictionary of integer vertices and sets of integer neighbors. 


def generateGraph(nodeCount: int, edgeProb: float) -> Graph:

    '''
    #sample graph
    #    --0
    #   / / |
    #  |  1-2
    #   | |/|
    #    -3-4
    graph = {
        0: {1, 2,3},  
        1: {0, 2,3},
        2: {0, 1, 3,4},
        3: {0,1,2,4},
        4: {2,3},

    }'''
    
    random.seed(42) #This line sets the random number generator's seed to 42.

    graph: Graph = {node: set() for node in range(nodeCount)} #This line initializes a graph by using the given vertices and creating their empty sets of adjacent vertices.

    """The nested for-loop with 5 lines will check whether the current coloring is valid or not."""
    for u in range(nodeCount): #This line uses the outer loop to visit the vertices in the graph.
        for v in range(u + 1, nodeCount): #This line uses the inner loop to visit the vertices's neighbors or adjacent vertices in the graph.
            if random.random() < edgeProb: #The if-statement with 3 lines will check if the random number generator's value < the probability of edge.
                graph[u].add(v) #This line connects adjacent vertex to vertex by an edge.
                graph[v].add(u) #This line connects vertex to adjacent vertex by an edge.


    print("Graph:") #This line prints the "Graph:" message.
    for node, neighbours in graph.items(): #This line uses the for-loop to obtain the vertices and the adjacent vertices.
        print(f"{node}: {sorted(neighbours)}") #This line prints the vertices and the sorted sets of their corresponding vertices of the graph.

    return graph #This line returns the graph.

def main() -> None:

    graph = generateGraph(17, 0.2) #This line defines the graph variable that generates a graph as a dictionary of vertices and sets of their adjacent vertices by using the number of vertices and probability of edge.

    k = 3 #This line defines the k variable and sets it to 4 as the maximum number of allowed colors.

    print(f"Checking if graph can be solved with {k} colours or less...") #This line prints the "Checking if graph can be solved with {k} colours or less..." message.

    start = time.perf_counter() #This line defines the start variable that measures and records the starting time of Graph Coloring.
    validity = findSolution.check_k(graph, k) #This line defines the validity variable that uses the check_k() graph function to find the solution of Graph Coloring.
    elapsed = time.perf_counter() #This line defines the elapsed variable that measures and records the ending time of Graph Coloring.
    totaltimebacktrack = elapsed - start #This line defines the totaltimebacktrack variable that finds the difference between the ending time and the starting time of Graph Coloring.

    print("Solutions status:", validity) #This line prints the solution status or result of Graph Coloring.
    print("Time to determine: ", totaltimebacktrack, "seconds") #This line prints the time of the solution of Graph Coloring in seconds.
    print("Milliseconds: ", totaltimebacktrack * 1000, "\n") #This line converts the time from seconds to milliseconds.
    
    start2 = time.perf_counter() #This line defines the start2 variable that measures and records the starting time of Graph Coloring.
    validity2 = findSolution.check_k_backtrack(graph, k) #This line defines the validity2 variable that uses the check_k_backtrack() graph function to find the solution of Graph Coloring.
    elapsed2 = time.perf_counter() #This line defines the elapsed2 variable that measures and records the ending time of Graph Coloring.
    totaltimebacktrack2 = elapsed2 - start2 #This line defines the totaltimebacktrack2 variable that finds the difference between the ending time and the starting time of Graph Coloring.

    print("Solutions status:", validity2) #This line prints the solution status or result of Graph Coloring.
    print("Time to determine: ", totaltimebacktrack2, "seconds") #This line prints the time of the solution of Graph Coloring in seconds.
    print("Milliseconds: ", totaltimebacktrack2 * 1000, "\n") #This line converts the time from seconds to milliseconds.
    
    start3 = time.perf_counter() #This line defines the start3 variable that measures and records the starting time of Graph Coloring.
    validity3 = findSolution.check_k_dsatur(graph, k) #This line defines the validity3 variable that uses the check_k_dsatur() graph function to find the solution of Graph Coloring.
    elapsed3 = time.perf_counter() #This line defines the elapsed3 variable that measures and records the ending time of Graph Coloring.
    totaltimedsatur = elapsed3 - start3 #This line defines the totaltimedsatur variable that finds the difference between the ending time and the starting time of Graph Coloring.

    print("Solutions status:", validity3) #This line prints the solution status or result of Graph Coloring.
    print("Time to determine: ", totaltimedsatur, "seconds") #This line prints the time of the solution of Graph Coloring in seconds.
    print("Milliseconds: ", totaltimedsatur * 1000) #This line converts the time from seconds to milliseconds.
    
    arr = [totaltimebacktrack, totaltimebacktrack2, totaltimedsatur]
    print(arr)
    print(min(arr))

if __name__ == "__main__": #The if-statement with 2 lines will check if this code runs directly.
    main() #This line uses the main() function that runs the entire program of Graph Coloring.
