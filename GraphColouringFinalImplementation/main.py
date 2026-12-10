from __future__ import annotations


import random
from typing import Dict, Set, Iterable
import findSolution
import verifier
import findK
import time
import csv
import queue
import time
import multiprocessing as mp
from collections import OrderedDict
from func_timeout import func_timeout, FunctionTimedOut   # pip install func_timeout


Graph = Dict[int, Set[int]]


# ---------------------------------------------------------------------------
# Timeout Handler
# ---------------------------------------------------------------------------

'''
#used for verification
DEFAULT_CONFIGS = [(n, e) for n in (5, 15, 25)
                          for e in (0.1, 0.25, 0.5, 0.75, 0.9)]
'''
DEFAULT_CONFIGS = [(n, e) for n in (5, 15, 25)
                          for e in (0.1, 0.25, 0.5, 0.75, 0.9)]

def run_with_timeout(func, args, timeout):
    try:
        return "ok", func_timeout(timeout, func, args=args)
    except FunctionTimedOut:
        return "timeout", None


def _already_beaten(timeout_configs, n, e):
    return any(n >= n_t and e >= e_t for n_t, e_t in timeout_configs)


def _write_csv(path, algorithms, configs, cells):
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Algorithm"] + [f"n = {n} e = {e}" for n, e in configs])
        for name, _ in algorithms:
            w.writerow([name] + [cells.get((name, (n, e)), "") for n, e in configs])
    print(f"\nResults written to {path}")


def benchmark_for_verification(configs=DEFAULT_CONFIGS, timeout=10.0,
              valid_csv="results_valid.csv",
              invalid_csv="results_invalid.csv"):
    algorithms = [
        ("Brute Force",         findSolution.check_k),
        ("Evan Backtracking",   findSolution.check_k_backtrack),
        ("Chetan Backtracking", findSolution.check_k_chetan),
        ("D Satur",             findSolution.check_k_dsatur_backtracking),
        ("Greedy D Satur",      findSolution.check_k_dsatur_greedy),
    ]

    valid_timeouts   = {name: [] for name, _ in algorithms}
    invalid_timeouts = {name: [] for name, _ in algorithms}
    valid_cells   = {}
    invalid_cells = {}

    for n, e in configs:
        graph = generateGraph(n, e)
        dk, _ = findK.zykov_coloring(graph)
        k_true, k_false = dk, dk - 1

        print(f"\n\nGraph Details")
        print(f"Number of Nodes: ", n)
        print(f"Edge Weighting: ", e)
        print(f"Minimum Colours Needed to Colour the Graph: ", dk)

        # ---------------- Phase 1: k_true ----------------
        print(f"\n\nBegin Verification Where K is Valid")
        for name, func in algorithms:
            print(f"\n{name}")

            if _already_beaten(valid_timeouts[name], n, e):
                print("Runtime: ", "timeout")
                print("Algorithm Correctness: ", "n/a")
                valid_cells[(name, (n, e))] = "timeout"
                continue

            start = time.perf_counter()
            status, result = run_with_timeout(func, (graph, k_true), timeout)
            elapsed = time.perf_counter() - start

            if status == "timeout":
                print("Runtime: ", "timeout")
                print("Algorithm Correctness: ", "n/a")
                valid_cells[(name, (n, e))] = "timeout"
                valid_timeouts[name].append((n, e))
            else:
                print("Runtime: ", elapsed)
                ok = (result[0] == True)
                print("Algorithm Correctness: ", ok)
                valid_cells[(name, (n, e))] = f"{elapsed:.6f}" if ok else "incorrect"

        # ---------------- Phase 2: k_false ----------------
        print(f"\n\nBegin Verification Where K is NOT Valid")
        for name, func in algorithms:
            print(f"\n{name}")

            # If k_true already timed out on this config, we don't waste time on k_false
            if valid_cells.get((name, (n, e))) == "timeout":
                print("Runtime: ", "timeout")
                print("Algorithm Correctness: ", "n/a")
                invalid_cells[(name, (n, e))] = "timeout"
                invalid_timeouts[name].append((n, e))
                continue

            if _already_beaten(invalid_timeouts[name], n, e):
                print("Runtime: ", "timeout")
                print("Algorithm Correctness: ", "n/a")
                invalid_cells[(name, (n, e))] = "timeout"
                continue

            start = time.perf_counter()
            status, result = run_with_timeout(func, (graph, k_false), timeout)
            elapsed = time.perf_counter() - start

            if status == "timeout":
                print("Runtime: ", "timeout")
                print("Algorithm Correctness: ", "n/a")
                invalid_cells[(name, (n, e))] = "timeout"
                invalid_timeouts[name].append((n, e))
            else:
                print("Runtime: ", elapsed)
                ok = (result[0] == False)
                print("Algorithm Correctness: ", ok)
                invalid_cells[(name, (n, e))] = f"{elapsed:.6f}" if ok else "incorrect"

    _write_csv(valid_csv,   algorithms, configs, valid_cells)
    _write_csv(invalid_csv, algorithms, configs, invalid_cells)


#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

def benchmark_for_finding_k(configs=DEFAULT_CONFIGS, timeout=60.0, csv_path="results.csv"):
    algorithms = [
        ("Zykov",                                      findK.zykov_coloring),
        ("Back Tracking Algorithm With Decrement",     findK.find_k_decrement),
        ("Back Tracking Algorithm With Binary Search", findK.find_k_binary),
        ("Greedy Linear Runtime",                      findK.find_k_greedy),
        ("Greedy Algorithm With Decrement",            findK.find_k_decrement_greedy),
        ("Greedy Algorithm With Binary Search",        findK.find_k_binary_greedy),
    ]
    ref_name = "Zykov"

    timeout_configs = {name: [] for name, _ in algorithms}
    cells = {}

    for n, e in configs:
        graph = generateGraph(n, e)

        print(f"\n\nGraph Details")
        print(f"Number of Nodes: ", n)
        print(f"Edge Weighting: ", e)

        dk = None  # reference chromatic number (from decrement), if it completes

        for name, func in algorithms:
            print(f"\n\n{name}")

            # Skip-harder rule: same as the valid/invalid harness
            if _already_beaten(timeout_configs[name], n, e):
                print("Runtime: ", "timeout")
                print("Correctness: ", "n/a")
                print("K: ", "n/a")
                cells[(name, (n, e))] = "timeout"
                continue

            start = time.perf_counter()
            status, result = run_with_timeout(func, (graph,), timeout)
            elapsed = time.perf_counter() - start

            if status == "timeout":
                print("Runtime: ", "timeout")
                print("Correctness: ", "n/a")
                print("K: ", "n/a")
                cells[(name, (n, e))] = "timeout"
                timeout_configs[name].append((n, e))
                continue

            k, colouring = result
            print("Runtime: ", elapsed)
            print("K: ", k)

            if name == ref_name:
                dk = k
                print("Correctness: ", True)
                cells[(name, (n, e))] = f"{elapsed:.6f}"
            elif dk is None:
                print("Correctness: ", "n/a (reference timed out)")
                cells[(name, (n, e))] = f"{elapsed:.6f}?"
            else:
                ok = (dk == k)
                print("Correctness: ", ok)
                cells[(name, (n, e))] = f"{elapsed:.6f}" if ok else "incorrect"

    with open(csv_path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Algorithm"] + [f"n = {n} e = {e}" for n, e in configs])
        for name, _ in algorithms:
            w.writerow([name] + [cells.get((name, (n, e)), "") for n, e in configs])

    print(f"\nResults written to {csv_path}")

# ---------------------------------------------------------------------------
# Graph Generation
# ---------------------------------------------------------------------------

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

    '''
    graph_greedy_fails_small = {
        0: {2},
        1: {3},
        2: {0, 3},
        3: {1, 2},
    }'''

    
    random.seed(42)

    graph: Graph = {node: set() for node in range(nodeCount)}

    for u in range(nodeCount):
        for v in range(u + 1, nodeCount):
            if random.random() < edgeProb:
                graph[u].add(v)
                graph[v].add(u)


    #print garph
    #print("Graph:")
    #for node, neighbours in graph.items():
        #print(f"{node}: {sorted(neighbours)}")

    return graph



def main() -> None:
    benchmark_for_verification(configs=DEFAULT_CONFIGS, timeout=60.0)
    benchmark_for_finding_k(configs=DEFAULT_CONFIGS, timeout=180.0)



    
    
    


if __name__ == "__main__":
    main()
