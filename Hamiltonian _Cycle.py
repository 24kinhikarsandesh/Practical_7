def is_safe(v, pos, path, graph):
    
    if graph[path[pos - 1]][v] == 0:
        return False

    if v in path:
        return False

    return True

def hamiltonian_cycle_util(graph, path, pos):

    if pos == len(graph):
       
        return graph[path[pos - 1]][path[0]] == 1

    for v in range(1, len(graph)):
        if is_safe(v, pos, path, graph):
            path[pos] = v
            if hamiltonian_cycle_util(graph, path, pos + 1):
                return True
            path[pos] = -1
    return False

def hamiltonian_cycle(graph, vertices):
    n = len(graph)
    path = [-1] * n
    path[0] = 0  # Start from headquarters (vertex 0)

    if not hamiltonian_cycle_util(graph, path, 1):
        print("No Hamiltonian Cycle .")
        return False
    print(" Hamiltonian Cycle found :")
    for i in range(n):
        print(vertices[path[i]], end=" → ")
    print(vertices[path[0]])  
    return True

graph1 = [
    [0, 1, 1, 0, 1],
    [1, 0, 1, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 1, 1, 0, 1],
    [1, 0, 0, 1, 0]
]
vertices1 = ['A', 'B', 'C', 'D', 'E']

print("Example 1: ")
hamiltonian_cycle(graph1, vertices1)
print("\n" + "-" * 60 + "\n")

graph2 = [
    [0, 1, 1, 0, 1],
    [1, 0, 1, 1, 0],
    [1, 1, 0, 1, 1],
    [0, 1, 1, 0, 1],
    [1, 0, 1, 1, 0]
]
vertices2 = ['T', 'M', 'S', 'H', 'C']

print("Example 2 :")
hamiltonian_cycle(graph2, vertices2)
