"""DIJKSTRA SHORTEST PATH WITH ADJACENCY MATRIX
Theory: Dijkstra finds shortest paths from a source in a weighted graph
with non-negative edge weights. INF represents no edge; parent records
the predecessor so each shortest path can be reconstructed.
Algorithm: initialize source distance 0 and others INF; repeatedly select
the unvisited vertex with minimum distance; mark it visited and relax its
neighbours using dist[u]+weight[u][v]; stop when no reachable vertex remains.
Complexity: O(V^2) time with adjacency matrix; O(V^2) matrix storage plus
O(V) auxiliary arrays. Negative weights are not supported.
"""
INF=float("inf"); n=0; graph=[]
def create_graph():
    global n,graph
    n=int(input("Enter number of vertices: "))
    graph=[[INF for _ in range(n)] for _ in range(n)]
    for i in range(n): graph[i][i]=0
    e=int(input("Enter number of edges: "))
    print("Enter edge details (source destination weight)")
    print("Vertices should be numbered from 0 to",n-1)
    for _ in range(e):
        u,v,w=map(int,input("Enter edge: ").split())
        if 0<=u<n and 0<=v<n and w>=0: graph[u][v]=w; graph[v][u]=w
        else: print("Invalid edge or negative weight!")
    print("Weighted graph created successfully.")
def display_graph():
    if n==0: print("Create the graph first."); return
    print("\nWeighted Adjacency Matrix:")
    for row in graph: print("\t".join("INF" if x==INF else str(x) for x in row))
def dijkstra(source):
    if source<0 or source>=n: print("Invalid source vertex."); return
    dist=[INF]*n; visited=[False]*n; parent=[-1]*n; dist[source]=0
    for _ in range(n):
        best=INF; current=-1
        for j in range(n):
            if not visited[j] and dist[j]<best: best=dist[j]; current=j
        if current==-1: break
        visited[current]=True
        for v in range(n):
            if not visited[v] and graph[current][v]!=INF:
                new=dist[current]+graph[current][v]
                if new<dist[v]: dist[v]=new; parent[v]=current
    print("\nShortest Paths from Source Vertex:",source)
    print("--------------------------------------")
    for v in range(n):
        if dist[v]==INF: print("Vertex",v,": Not reachable")
        else:
            path=[]; temp=v
            while temp!=-1: path.append(temp); temp=parent[temp]
            path.reverse()
            print("Vertex:",v); print("Shortest Distance:",dist[v])
            print("Shortest Path:"," -> ".join(map(str,path)))
            print("--------------------------------------")
if __name__=="__main__":
    while True:
        print("\n--- DIJKSTRA'S ALGORITHM ---\n1. Create Weighted Graph\n2. Display Adjacency Matrix\n3. Find Shortest Paths\n4. Exit")
        c=input("Enter your choice: ")
        if c=="1": create_graph()
        elif c=="2": display_graph()
        elif c=="3":
            if n==0: print("Create the graph first.")
            else: dijkstra(int(input("Enter source vertex: ")))
        elif c=="4": print("Program terminated."); break
        else: print("Invalid choice!")
