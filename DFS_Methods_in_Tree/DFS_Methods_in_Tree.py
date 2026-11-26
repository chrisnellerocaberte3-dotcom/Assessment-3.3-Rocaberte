
# DFS METHODS IN TREE
# Name: CHRISNELLE ROCABERTE

# Create a Node class
class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


# Create tree using array
def createTree(letters, i, size):

    if i >= size:
        return None

    root = Node(letters[i])

    root.left = createTree(letters, 2 * i + 1, size)
    root.right = createTree(letters, 2 * i + 2, size)

    return root


# PreOrder: Root, Left, Right
def preOrder(root):

    if root is None:
        return

    print(root.data, end=" ")
    preOrder(root.left)
    preOrder(root.right)


# InOrder: Left, Root, Right
def inOrder(root):

    if root is None:
        return

    inOrder(root.left)
    print(root.data, end=" ")
    inOrder(root.right)


# PostOrder: Left, Right, Root
def postOrder(root):

    if root is None:
        return

    postOrder(root.left)
    postOrder(root.right)
    print(root.data, end=" ")


# Main Program
if __name__ == "__main__":

    letters = [
        'C', 'H', 'R', 'I', 'S',
        'N', 'E', 'L', 'L', 'E',
        'R', 'O', 'C', 'A', 'B',
        'E', 'R', 'T', 'E'
    ]

    size = len(letters)

    root = createTree(letters, 0, size)

    print("DFS METHODS IN TREE")
    print("Name: CHRISNELLE ROCABERTE\n")

    print("PreOrder Traversal:")
    preOrder(root)

    print("\n\nInOrder Traversal:")
    inOrder(root)

    print("\n\nPostOrder Traversal:")
    postOrder(root)

    print()
