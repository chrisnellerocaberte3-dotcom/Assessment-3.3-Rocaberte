from collections import deque


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def build_tree(name):
    nodes = [Node(ch) for ch in name]
    for i in range(len(nodes)):
        left, right = 2 * i + 1, 2 * i + 2
        if left < len(nodes):
            nodes[i].left = nodes[left]
        if right < len(nodes):
            nodes[i].right = nodes[right]
    return nodes[0] if nodes else None


def bfs(root):
    result = []
    if root is None:
        return result
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.data)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result


def preorder(node, result=None):
    if result is None:
        result = []
    if node:
        result.append(node.data)
        preorder(node.left, result)
        preorder(node.right, result)
    return result


def inorder(node, result=None):
    if result is None:
        result = []
    if node:
        inorder(node.left, result)
        result.append(node.data)
        inorder(node.right, result)
    return result


def postorder(node, result=None):
    if result is None:
        result = []
    if node:
        postorder(node.left, result)
        postorder(node.right, result)
        result.append(node.data)
    return result


def print_tree(node, prefix="", is_left=True, is_root=True):
    if node is None:
        return
    if is_root:
        print(node.data)
    else:
        print(prefix + ("|-- L: " if is_left else "`-- R: ") + node.data)
    child_prefix = prefix if is_root else prefix + ("|   " if is_left else "    ")
    if node.left or node.right:
        print_tree(node.left, child_prefix, True, False)
        print_tree(node.right, child_prefix, False, False)


if __name__ == "__main__":
    NAME = "ROCABERTE"
    root = build_tree(NAME)

    print(f"Binary Tree for: {NAME}\n")
    print_tree(root)
    print()
    print("BFS (Level-Order):", " ".join(bfs(root)))
    print("DFS Preorder     :", " ".join(preorder(root)))
    print("DFS Inorder      :", " ".join(inorder(root)))
    print("DFS Postorder    :", " ".join(postorder(root)))