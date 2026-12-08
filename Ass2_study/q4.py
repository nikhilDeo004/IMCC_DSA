
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # 1. Insert Score
    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        else:
            root.right = self.insert(root.right, data)

        return root

    # 2. Display in Ascending Order
    def inorder(self, root):
        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # 3. Find Lowest Score
    def lowest(self):
        temp = self.root

        if temp is None:
            return None

        while temp.left is not None:
            temp = temp.left

        return temp.data

    # 3. Find Highest Score
    def highest(self):
        temp = self.root

        if temp is None:
            return None

        while temp.right is not None:
            temp = temp.right

        return temp.data

    # 4. Count Scores Above 50
    def count_above(self, root):
        if root is None:
            return 0

        count = 0

        if root.data > 50:
            count = 1

        return (count +
                self.count_above(root.left) +
                self.count_above(root.right))

    # 5. Search Score
    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True

        if key < root.data:
            return self.search(root.left, key)

        return self.search(root.right, key)

    # Helper: Find Minimum Node
    def find_min(self, root):
        while root.left is not None:
            root = root.left

        return root

    # 6. Delete Score
    def delete(self, root, key):
        if root is None:
            return None

        if key < root.data:
            root.left = self.delete(root.left, key)

        elif key > root.data:
            root.right = self.delete(root.right, key)

        else:
            # Case 1: No left child
            if root.left is None:
                return root.right

            # Case 2: No right child
            if root.right is None:
                return root.left

            # Case 3: Two children
            temp = self.find_min(root.right)
            root.data = temp.data
            root.right = self.delete(root.right, temp.data)

        return root

    # 7. Find Average
    def total_sum(self, root):
        if root is None:
            return 0

        return (root.data +
                self.total_sum(root.left) +
                self.total_sum(root.right))

    def count(self, root):
        if root is None:
            return 0

        return 1 + self.count(root.left) + self.count(root.right)

    def average(self):
        total = self.total_sum(self.root)
        n = self.count(self.root)

        if n == 0:
            print("No Scores Available")
        else:
            print("Average:", total / n)


# Main Program
b = BST()

scores = [45, 78, 32, 89, 56, 92,
          67, 34, 85, 73, 61, 98]

for score in scores:
    b.root = b.insert(b.root, score)

print("Ascending Order:")
b.inorder(b.root)

print("\n\nLowest Score:", b.lowest())
print("Highest Score:", b.highest())

print("Students Above 50:", b.count_above(b.root))

print("Search 67:", b.search(b.root, 67))

print("\nBefore Deletion:")
b.inorder(b.root)

b.root = b.delete(b.root, 67)

print("\n\nAfter Deletion:")
b.inorder(b.root)

print("\n")
b.average()
