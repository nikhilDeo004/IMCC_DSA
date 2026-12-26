class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        new_node = Node(data)
        if self.root is None:
            self.root = new_node
            return

        temp = self.root
        while temp:
            if data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                temp = temp.left
            elif data > temp.data:
                if temp.right is None:
                    temp.right = new_node
                    return
                temp = temp.right
            else:
                return  # Duplicate values are ignored

    def search(self, key):
        temp = self.root
        while temp:
            if key == temp.data:
                print(key, "is present in the tree")
                return
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        print(key, "is not present in the tree")

    def _find_min_node(self, node):
        temp = node
        while temp.left:
            temp = temp.left
        return temp

    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, current, key):
        if current is None:
            return None

        if key < current.data:
            current.left = self._delete_recursive(current.left, key)
        elif key > current.data:
            current.right = self._delete_recursive(current.right, key)
        else:
            # Case 1: Leaf node or only right child
            if current.left is None:
                return current.right
            # Case 2: Only left child
            elif current.right is None:
                return current.left
            # Case 3: Two children (replace with inorder successor)
            successor = self._find_min_node(current.right)
            current.data = successor.data
            current.right = self._delete_recursive(current.right, successor.data)

        return current

    def minimum(self):
        if self.root is None:
            print("Tree is empty")
            return
        print(self._find_min_node(self.root).data)

    def maximum(self):
        if self.root is None:
            print("Tree is empty")
            return
        temp = self.root
        while temp.right:
            temp = temp.right
        print(temp.data)

    def height(self, current):
        if current is None:
            return 0
        return 1 + max(self.height(current.left), self.height(current.right))

    def count(self, current):
        if current is None:
            return 0
        return 1 + self.count(current.left) + self.count(current.right)

    def inorder(self, current):
        if current:
            self.inorder(current.left)
            print(current.data, end=" ")
            self.inorder(current.right)

    def preorder(self, current):
        if current:
            print(current.data, end=" ")
            self.preorder(current.left)
            self.preorder(current.right)

    def postorder(self, current):
        if current:
            self.postorder(current.left)
            self.postorder(current.right)
            print(current.data, end=" ")


if __name__ == "__main__":
    tree = BST()

    values = [50, 30, 70, 20, 40, 60, 80]
    for value in values:
        tree.insert(value)

    print("Search:")
    tree.search(40)
    tree.search(99)

    print("\nMinimum:")
    tree.minimum()

    print("Maximum:")
    tree.maximum()

    print("\nHeight:", tree.height(tree.root))
    print("Total Nodes:", tree.count(tree.root))

    print("\nInorder:")
    tree.inorder(tree.root)
    print()

    print("Preorder:")
    tree.preorder(tree.root)
    print()

    print("Postorder:")
    tree.postorder(tree.root)
    print()

    print("\nDeleting 30 (two children) and 20 (leaf)...")
    tree.delete(30)
    tree.delete(20)

    print("Inorder after deletion:")
    tree.inorder(tree.root)
    print()
    print("Total Nodes after deletion:", tree.count(tree.root))
