"""GRAPH ADJACENCY LIST, BFS AND DFS
Theory: An adjacency list stores each vertex's neighbours. BFS explores by
levels using a queue; DFS explores deeply before backtracking using recursion.
Algorithm: add undirected edge u-v to both lists. BFS enqueues start, then
dequeues each vertex and enqueues unvisited neighbours. DFS marks/displays
current vertex and recursively visits unvisited neighbours.
Complexity: building graph O(V+E) time and space; BFS/DFS O(V+E) time,
O(V) auxiliary space for visited and queue/recursion stack.
"""
from collections import deque
graph={}
def add_vertex(v):
    if v not in graph: graph[v]=[]
def add_edge(u,v):
    add_vertex(u); add_vertex(v); graph[u].append(v); graph[v].append(u)
def display_graph():
    if not graph: print("Graph is Empty"); return
    print("\nAdjacency List:")
    for v in graph: print(v,"->",graph[v])
def bfs(start):
    if start not in graph: print("Starting vertex not found."); return
    visited={start}; q=deque([start]); print("BFS Traversal:",end=" ")
    while q:
        v=q.popleft(); print(v,end=" ")
        for w in graph[v]:
            if w not in visited: visited.add(w); q.append(w)
    print()
def dfs_util(v,visited):
    visited.add(v); print(v,end=" ")
    for w in graph[v]:
        if w not in visited: dfs_util(w,visited)
def dfs(start):
    if start not in graph: print("Starting vertex not found."); return
    print("DFS Traversal:",end=" "); dfs_util(start,set()); print()
if __name__=="__main__":
    while True:
        print("\n--- GRAPH MENU ---\n1. Add Vertex\n2. Add Edge\n3. Display Adjacency List\n4. BFS Traversal\n5. DFS Traversal\n6. Exit")
        c=input("Enter your choice: ")
        if c=="1": add_vertex(input("Enter vertex: ")); print("Vertex added successfully.")
        elif c=="2": add_edge(input("Enter first vertex: "),input("Enter second vertex: ")); print("Edge added successfully.")
        elif c=="3": display_graph()
        elif c=="4": bfs(input("Enter starting vertex: "))
        elif c=="5": dfs(input("Enter starting vertex: "))
        elif c=="6": print("Program terminated."); break
        else: print("Invalid choice. Please try again.")
