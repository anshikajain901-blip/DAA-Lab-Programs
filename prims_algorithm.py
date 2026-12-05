Question12
Write a Python program to implement Prim's Algorithm to find the Minimum Spanning Tree (MST) of a weighted undirected graph.

# Prim's Algorithm

def prim(graph, start):
    visited = {start}
    mst = []
    total_cost = 0

    while len(visited) < len(graph):
        min_edge = None
        min_weight = float('inf')

        for u in visited:
            for v, weight in graph[u]:
                if v not in visited and weight < min_weight:
                    min_weight = weight
                    min_edge = (u, v, weight)

        if min_edge is None:
            print("Graph is disconnected")
            return

        u, v, weight = min_edge
        visited.add(v)
        mst.append((u, v, weight))
        total_cost += weight

    print("Minimum Spanning Tree:", mst)
    print("Total Cost:", total_cost)


graph = {
    0: [(1, 2), (3, 6)],
    1: [(0, 2), (2, 3), (3, 8), (4, 5)],
    2: [(1, 3), (4, 7)],
    3: [(0, 6), (1, 8), (4, 9)],
    4: [(1, 5), (2, 7), (3, 9)]
}

prim(graph, 0)
