class node:
    def __init__(self, info):
        self.info = info
        self.left = None
        self.right = None


def insert(root, data):
    if root is None:
        return node(data)
    if data < root.info:
        root.left = insert(root.left, data)
    elif data > root.info:
        root.right = insert(root.right, data)
    return root


def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.info, end=" ")
        inorder(root.right)


if __name__ == "__main__":
    root = None
    numeros = [4, 2, 7, 1, 3, 6, 9]
    for numero in numeros:
        root = insert(root, numero)
    print("Arbol en orden:")
    inorder(root)
