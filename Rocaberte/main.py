import binary_tree
import graph


def main():
    name = "ROCABERTE"

    # ---------- Binary Tree ----------
    root = binary_tree.build_tree(name)
    print("=" * 40)
    print(f"BINARY TREE: {name}")
    print("=" * 40)
    binary_tree.print_tree(root)
    print()
    print("BFS (Level-Order):", " ".join(binary_tree.bfs(root)))
    print("DFS Preorder     :", " ".join(binary_tree.preorder(root)))
    print("DFS Inorder      :", " ".join(binary_tree.inorder(root)))
    print("DFS Postorder    :", " ".join(binary_tree.postorder(root)))

    # ---------- Graph ----------
    g = graph.build_graph(name)
    start = name[0]
    print()
    print("=" * 40)
    print(f"GRAPH: {name}")
    print("=" * 40)
    print("Adjacency List:")
    for vertex, neighbors in g.items():
        print(f"  {vertex} -> {', '.join(neighbors)}")
    print(f"\nStarting vertex: {start}")
    print("BFS:", " ".join(graph.bfs(g, start)))
    print("DFS:", " ".join(graph.dfs(g, start)))


if __name__ == "__main__":
    main()