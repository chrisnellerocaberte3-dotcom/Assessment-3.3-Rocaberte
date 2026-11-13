from collections import deque


def build_graph(name):
    graph = {}
    for ch in name:
        graph.setdefault(ch, [])
    for i in range(len(name) - 1):
        u, v = name[i], name[i + 1]
        if u != v and v not in graph[u]:
            graph[u].append(v)
            graph[v].append(u)
    return graph


def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        v = queue.popleft()
        order.append(v)
        for n in graph[v]:
            if n not in visited:
                visited.add(n)
                queue.append(n)
    return order


def dfs(graph, v, visited=None, order=None):
    if visited is None:
        visited, order = set(), []
    visited.add(v)
    order.append(v)
    for n in graph[v]:
        if n not in visited:
            dfs(graph, n, visited, order)
    return order


if __name__ == "__main__":
    NAME = "ROCABERTE"
    graph = build_graph(NAME)
    start = NAME[0]

    print(f"Graph for: {NAME}\n")
    print("Adjacency List:")
    for vertex, neighbors in graph.items():
        print(f"  {vertex} -> {', '.join(neighbors)}")

    edges = sorted({tuple(sorted((u, v))) for u in graph for v in graph[u]})
    print(f"\nVertices ({len(graph)}):", " ".join(graph))
    print(f"Edges    ({len(edges)}):", ", ".join(f"{u}-{v}" for u, v in edges))
    print(f"\nStarting vertex: {start}")
    print("BFS:", " ".join(bfs(graph, start)))
    print("DFS:", " ".join(dfs(graph, start)))