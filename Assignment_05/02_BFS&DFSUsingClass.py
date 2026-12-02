# Question: 
# 2. BFS & DFS using Class in Python.



# Code:
class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append(v)
        self.graph[v].append(u)

    def dfs(self, node, visited=None):
        if visited is None:
            visited = set()

        visited.add(node)
        print(node, end=" ")

        for neighbor in self.graph[node]:
            if neighbor not in visited:
                self.dfs(neighbor, visited)

    def bfs(self, start):
        visited = set()
        queue = [start]

        visited.add(start)

        while queue:
            node = queue.pop(0)
            print(node, end=" ")

            for neighbor in self.graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)


g = Graph()


g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 3)
g.add_edge(1, 4)
g.add_edge(2, 5)


print("DFS Traversal:")
g.dfs(0)

print("\n\nBFS Traversal:")
g.bfs(0)

print()



# Output:
#  DFS Traversal:
# 0 1 3 4 2 5 

# BFS Traversal:
# 0 1 2 3 4 5 