
# 1. Create an undirected graph using a dictionary.
graph = {}


def create_a_graph(v1, v2):
    if v1 not in graph:
        graph[v1] = []

    if v2 not in graph:
        graph[v2] = []

    graph[v1].append(v2)
    graph[v2].append(v1)

    return graph


print(create_a_graph("A", "B"))
print(create_a_graph("A", "C"))
print(create_a_graph("A", "D"))
print(create_a_graph("C", "D"))


# 2. Another undirected graph implementation.
Graph = {}


def undirected_graph(v1, v2):
    if v1 not in Graph:
        Graph[v1] = []

    if v2 not in Graph:
        Graph[v2] = []

    Graph[v1].append(v2)
    Graph[v2].append(v1)

    return Graph


print(undirected_graph("A", "B"))
print(undirected_graph("A", "C"))
print(undirected_graph("C", "B"))


# 3. Create a directed graph.
Graph = {}


def directed_graph(v1, v2):
    if v1 not in Graph:
        Graph[v1] = []

    if v2 not in Graph:
        Graph[v2] = []

    Graph[v1].append(v2)

    return Graph


print(directed_graph("A", "B"))
print(directed_graph("B", "C"))


# 4. Facebook friend recommendation.
def friend_recommendation(graph, person):
    lst = []

    if person not in graph:
        return lst

    for i in graph[person]:
        for j in graph[i]:
            if j != person and j not in graph[person] and j not in lst:
                lst.append(j)

    return lst


graph = {
    "p1": ["p2", "p3"],
    "p2": ["p1", "p4"],
    "p3": ["p1", "p4"],
    "p4": ["p2", "p3"]
}

friend = "p1"
print(friend_recommendation(graph, friend))


# 5. Display the direct friends of P1.
Graph = {
    "P1": ["P2", "P3"],
    "P2": ["P1", "P4"],
    "P3": ["P1", "P4"],
    "P4": ["P2", "P3"]
}

for persons in Graph["P1"]:
    print(persons)
