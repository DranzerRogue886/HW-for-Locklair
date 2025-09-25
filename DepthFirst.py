# DepthFirst.py
from collections import defaultdict


class Graph:
    def __init__(self, directed=True):
    
        self.graph = defaultdict(list)
        self.directed = directed

    def addEdge(self, u, v):
    
        self.graph[u].append(v)
        if not self.directed:
            self.graph[v].append(u)

    def DFSUtil(self, v, visited, result):

        visited.add(v)
        result.append(v)

        for neighbour in self.graph[v]:
            if neighbour not in visited:
                self.DFSUtil(neighbour, visited, result)

    def DFS(self, v):
        
        visited = set()
        result = []
        self.DFSUtil(v, visited, result)
        return result

    def DFSFull(self):
        
        visited = set()

        result = []
        for node in self.graph:
            if node not in visited:
                self.DFSUtil(node, visited, result)
        return result
# Example usage
if __name__ == "__main__":
    # Directed graph example
    g = Graph(directed=True)
    g.addEdge(0, 1)
    g.addEdge(0, 2)
    g.addEdge(1, 2)
    g.addEdge(2, 0)
    g.addEdge(2, 3)
    g.addEdge(3, 3)

    print("DFS starting from vertex 2:", g.DFS(2))
    print("DFS covering all components:", g.DFSFull())

    # Undirected graph example
    g2 = Graph(directed=False)
    g2.addEdge(0, 1)
    g2.addEdge(0, 2)
    g2.addEdge(3, 4)

    print("DFS starting from vertex 0 (undirected):", g2.DFS(0))
    print("DFS covering all components (undirected):", g2.DFSFull())
