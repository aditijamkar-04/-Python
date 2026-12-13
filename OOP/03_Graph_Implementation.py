
# Undirected Graph Implementation

class Undirected_Graph_Implementation:
    def __init__(self):
        self.graph = {}

    def vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, v1, v2):
        if v1 not in self.graph:
            self.vertex(v1)

        if v2 not in self.graph:
            self.vertex(v2)

        self.graph[v1].append(v2)
        self.graph[v2].append(v1)

        return self.graph


# Undirected Graph Object

g = Undirected_Graph_Implementation()

print(g.add_edge("A", "B"))
print(g.add_edge("B", "C"))


# Directed Graph Implementation

class Directed_Graph_Implementation:
    def __init__(self):
        self.graph = {}

    def vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, v1, v2):
        if v1 not in self.graph:
            self.vertex(v1)

        if v2 not in self.graph:
            self.vertex(v2)

        # Directed edge: v1 -> v2
        self.graph[v1].append(v2)

        return self.graph


# Directed Graph Object

g = Directed_Graph_Implementation()

print(g.add_edge("A", "B"))
print(g.add_edge("B", "C"))


# Undirected Graph with Recommendation Method

class Undirected_Graph:
    def __init__(self):
        self.graph = {}

    def vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, v1, v2):
        if v1 not in self.graph:
            self.vertex(v1)

        if v2 not in self.graph:
            self.vertex(v2)

        self.graph[v1].append(v2)
        self.graph[v2].append(v1)

        return self.graph

    def recommandation(self, v1, v2):
        if v1 not in self.graph:
            self.vertex(v1)

        if v2 not in self.graph:
            self.vertex(v2)

        self.graph[v1].append(v2)
        self.graph[v2].append(v1)

        return self.graph


# Graph Object

g = Undirected_Graph()

g.add_edge("A", "B")

g.recommandation("B", "C")

print(g.graph)
