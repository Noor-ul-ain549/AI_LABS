class Graph:
    def __init__(self):
        self.graph = {}

    # Add an edge between two nodes
    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []

        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append(v)

    # DLS function
    def DLS(self, node , goal, limit, path):
        print(node, end=" ")

        if node == goal:
            return path + [node]

        if limit <= 0:
            return None

        for neighbour in self.graph[node]:
            result = self.DLS(neighbour, goal, limit - 1, path + [node])

            if result:
                return result

        return None

    # IDDFS function
    def IDDFS(self, start, goal, max_depth):
        for depth in range(max_depth + 1):
            print("\nDepth limit:", depth)

            result = self.DLS(start, goal, depth, [])

            if result:
                print("\nGoal found!")
                print("Path:", " -> ".join(result))
                return

        print("\nGoal not found!")


# Create graph object
g = Graph()

# Add edges
g.add_edge('A', 'B')
g.add_edge('A', 'F')
g.add_edge('A', 'D')
g.add_edge('A', 'E')
g.add_edge('B', 'K')
g.add_edge('B', 'J')
g.add_edge('K', 'N')
g.add_edge('K', 'M')
g.add_edge('D', 'G')
g.add_edge('E', 'C')
g.add_edge('E', 'H')
g.add_edge('E', 'I')
g.add_edge('I', 'L')


# Run DLS
print("DLS:")
result = g.DLS('A', 'G', 2, [])

if result:
    print("\nGoal found!")
    print("Path:", " -> ".join(result))
else:
    print("\nGoal not found!")


# Run IDDFS
print("\n\nIDDFS:")
g.IDDFS('A', 'G', 3)
