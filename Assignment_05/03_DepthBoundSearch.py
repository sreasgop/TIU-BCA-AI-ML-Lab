# Question:
# 3. Depth Bound Search in Python.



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

    def depth_bound_search(self, node, goal, limit, path):
        if node == goal:
            return path

        if limit == 0:
            return None

        for neighbor in self.graph[node]:
            if neighbor not in path:
                result = self.depth_bound_search(
                    neighbor, goal, limit - 1,
                    path + [neighbor]
                )

                if result is not None:
                    return result

        return None


g = Graph()


g.add_edge('A', 'B')
g.add_edge('A', 'C')
g.add_edge('B', 'D')
g.add_edge('B', 'E')
g.add_edge('C', 'F')
g.add_edge('D', 'G')


start = 'A'
goal = 'G'
limit = 3

print("Depth Bound Search:")

result = g.depth_bound_search(start, goal, limit, [start])

if result is not None:
    print("Goal found:", result)
else:
    print("Goal not found within depth limit")



# Output:
# Depth Bound Search:
# Goal found: ['A', 'B', 'D', 'G']