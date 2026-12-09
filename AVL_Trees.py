# AVL tree node
class Node:
    def __init__(self, x):
        self.key = x
        self.left = None
        self.right = None
        self.height = 1


# Get the height of a node
def height(node):
    if node is None:
        return 0

    return node.height


# Get the balance factor of a node
def getBalance(node):
    if node is None:
        return 0

    return height(node.left) - height(node.right)


# Perform a right rotation
def rightRotate(y):
    x = y.left
    temp = x.right

    x.right = y
    y.left = temp

    # Update heights
    y.height = 1 + max(height(y.left), height(y.right))
    x.height = 1 + max(height(x.left), height(x.right))

    return x


# Perform a left rotation
def leftRotate(x):
    y = x.right
    temp = y.left

    y.left = x
    x.right = temp

    # Update heights
    x.height = 1 + max(height(x.left), height(x.right))
    y.height = 1 + max(height(y.left), height(y.right))

    return y


# Insert a key into the AVL tree
def insertToAVL(node, key):

    # Insert the key as in a normal BST
    if node is None:
        return Node(key)

    if key < node.key:
        node.left = insertToAVL(node.left, key)
    elif key > node.key:
        node.right = insertToAVL(node.right, key)
    else:
        return node

    # Update the height
    node.height = 1 + max(height(node.left), height(node.right))

    # Get the balance factor
    balance = getBalance(node)

    # Left-Left case
    if balance > 1 and key < node.left.key:
        return rightRotate(node)

    # Right-Right case
    if balance < -1 and key > node.right.key:
        return leftRotate(node)

    # Left-Right case
    if balance > 1 and key > node.left.key:
        node.left = leftRotate(node.left)
        return rightRotate(node)

    # Right-Left case
    if balance < -1 and key < node.right.key:
        node.right = rightRotate(node.right)
        return leftRotate(node)

    return node


# Print preorder traversal
def preOrder(root):
    if root is None:
        return

    print(root.key, end=" ")
    preOrder(root.left)
    preOrder(root.right)


if __name__ == "__main__":
    root = None

    root = insertToAVL(root, 10)
    root = insertToAVL(root, 20)
    root = insertToAVL(root, 30)
    root = insertToAVL(root, 40)
    root = insertToAVL(root, 50)
    root = insertToAVL(root, 25)

    # Print the preorder traversal
    preOrder(root)
