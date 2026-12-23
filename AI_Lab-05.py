# Task 1: Implement the graph in Python and run BFS on it
from collections import deque
class Graph:
    def __init__(self):
        self.adj = {}                      # vertex -> list of neighbours
        #self.adj points to a 
    def add_edge(self, v, w):
        # make sure both vertices exist
        if v not in self.adj:
            self.adj[v] = []
        if w not in self.adj:
            self.adj[w] = []
        # undirected graph: add the edge both ways
        self.adj[v].append(w)
        self.adj[w].append(v)

    def bfs(self, s):
        visited = [s]                      # s is marked visited
        queue = deque([s])                 # s goes into the queue

        while queue:                       # while queue is not empty
            v = queue.popleft()            # remove front vertex
            print(v, end=" ")              # process it

            for w in self.adj[v]:          # look at all neighbours
                if w not in visited:       # if not visited
                    visited.append(w)      # mark visited
                    queue.append(w)        # add to queue
        print()
# ---- Build the graph from the diagram ----
g = Graph()
g.add_edge(0, 1)
g.add_edge(0, 4)
g.add_edge(1, 2)
g.add_edge(1, 3)
g.add_edge(1, 4)
g.add_edge(2, 3)
g.add_edge(3, 4)

print("BFS starting from vertex 0:")
g.bfs(0)

                                                    # TASK02
class Graph:
    def __init__(self):
        self.graph = {}

    def addEdge(self, v, w):
        if v not in self.graph:
            self.graph[v] = []

        if w not in self.graph:
            self.graph[w] = []

        self.graph[v].append(w)

    def BFS(self, start, goal):
        visited = []
        queue = [start]
        visited.append(start)

        while queue:
            node = queue.pop(0)
            print(node, end=" ")

            if node == goal:
                print("\nGoal found!")
                return

            for neighbor in self.graph[node]:
                if neighbor not in visited:
                    visited.append(neighbor)
                    queue.append(neighbor)

        print("\nGoal not found!")


g = Graph()

g.addEdge('A', 'B')
g.addEdge('A', 'F')
g.addEdge('A', 'D')
g.addEdge('A', 'E')

g.addEdge('B', 'K')
g.addEdge('B', 'J')

g.addEdge('D', 'G')

g.addEdge('E', 'C')
g.addEdge('E', 'H')
g.addEdge('E', 'I')

g.addEdge('K', 'N')
g.addEdge('K', 'M')

g.addEdge('I', 'L')

g.BFS('A', 'G')

#                                                  TASK03
class PriorityQueue:
    def __init__(self):
        self.pq = []

    def push(self, priority, item):
        self.pq.append((priority, item))

    def pop(self):
        self.pq.sort()
        return self.pq.pop(0)

    def display(self):
        while self.pq:
            priority, item = self.pop()
            print(item, "Priority:", priority)


pq = PriorityQueue()

pq.push(3, "C")
pq.push(1, "A")
pq.push(2, "B")

pq.display()
