
from collections import deque


class Graph:
    def __init__(self, V):
        self._V = V
        self._adj = [[] for _ in range(V)]

    # Part 2: Add an undirected edge
    def addEdge(self, u, v):
        self._adj[u].append(v)
        self._adj[v].append(u)  

    
    def neighbors(self, u):
        return self._adj[u]

    
    def display(self):
        print("\nADJACENCY LIST:")
        for u in range(self._V):
            print(f"{u}: {self._adj[u]}")

    # Part 3: Recursive DFS
    def dfsFrom(self, start):
        visited = [False] * self._V
        print("\nRECURSIVE DFS TRAVERSAL:")

        def dfsHelper(u):
            visited[u] = True
            print(u, end=" ")

            for v in self.neighbors(u):
                if not visited[v]:
                    dfsHelper(v)

        dfsHelper(start)
        print()

    # Part 4: Iterative DFS
    def iterativeDFS(self, start):
        visited = [False] * self._V
        stack = []

        stack.append(start)

        print("\nITERATIVE DFS TRAVERSAL:")

        while stack:
            u = stack.pop()

            if visited[u]:
                continue

            visited[u] = True
            print(u, end=" ")

            for v in reversed(self.neighbors(u)):
                if not visited[v]:
                    stack.append(v)

        print()

    # Part 5: Breadth-First Search
    def bfs(self, start):
        visited = [False] * self._V
        distance = [-1] * self._V
        parent = [-1] * self._V

        queue = deque()

        
        visited[start] = True
        distance[start] = 0
        queue.append(start)

        print("\nBFS TRAVERSAL:")

        while queue:
            u = queue.popleft()
            print(u, end=" ")

            for v in self.neighbors(u):
                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)

        print()

        print("\nDISTANCE ARRAY:")
        print(distance)

        print("\nPARENT ARRAY:")
        print(parent)

        return distance, parent


# MAIN PROGRAM
if __name__ == "__main__":

    
    g = Graph(6)
    
    g.addEdge(0, 1)
    g.addEdge(0, 2)
    g.addEdge(1, 3)
    g.addEdge(1, 4)
    g.addEdge(2, 5)
   
    g.display()
    
    g.dfsFrom(0)

    g.iterativeDFS(0)

    g.bfs(0)
