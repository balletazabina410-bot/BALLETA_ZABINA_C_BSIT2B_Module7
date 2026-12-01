from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def size(node):
    """Recursive size: total number of nodes."""
    if node is None:
        return 0
    return 1 + size(node.left) + size(node.right)

def height(node):
    """Recursive height in edges; empty tree -> -1, single node -> 0."""
    if node is None:
        return -1
    return 1 + max(height(node.left), height(node.right))

def iterative_size(root):
    """Iterative size using a level-order queue walk with a counter."""
    if root is None:
        return 0
    count = 0
    queue = deque([root])
    while queue:
        node = queue.popleft()
        count += 1
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return count

if __name__ == "__main__":
    # Build Problem 1's tree
    root = Node(15)
    root.left = Node(10)
    root.right = Node(25)
    root.left.left = Node(4)
    root.left.right = Node(12)
    root.right.left = Node(20)
    root.right.right = Node(30)
    root.left.left.left = Node(2)
    root.left.left.right = Node(6)

    print(f"Recursive Size: {size(root)}")
    print(f"Iterative Size: {iterative_size(root)}")
    print(f"Height:         {height(root)}")
