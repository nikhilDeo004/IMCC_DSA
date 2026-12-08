class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
class BST:
    def __init__(self):
        self.root=None
    def insert(self,data):
        new_node=Node(data)
        if self.root is None:
            self.root=new_node
            return
        temp=self.root
        while temp:
            if data < temp.data:
                if temp.left is None:
                    temp.left=new_node
                    return
                else:
                    temp=temp.left
            elif data > temp.data:
                if temp.right is None:
                    temp.right=new_node
                    return
                else:
                    temp=temp.right
            else:
                return

    def search(self,key):
        temp=self.root
        while temp:
            if key == temp.data:
                return print("Key found")
            elif key < temp.data:
                temp=temp.left
            else:
                temp=temp.right
        print("Key not found")

    def minimum(self):
        temp=self.root
        if temp is None:
            return print("Tree is empty")
        while temp.left:
            temp=temp.left
        return print(temp.data)

    def maximum(self):
        temp=self.root
        if temp is None:
            return print("Tree is empty")
        while temp.right:
            temp=temp.right
        return print(temp.data)

    def height(self,current):
        if current is None:
            return 0
        return 1 + max(
            self.height(current.left),
            self.height(current.right)
        )

    def count(self,current):
        if current is None:
            return 0
        return 1 + self.count(current.left) + self.count(current.right)

    def inorder(self,current):
        if current:
            self.inorder(current.left)
            print(current.data,end=" ")
            self.inorder(current.right)

    def preorder(self,current):
        if current:
            print(current.data,end=" ")
            self.preorder(current.left)
            self.preorder(current.right)


    def postorder(self,current):
        if current:
            self.postorder(current.left)
            self.postorder(current.right)
            print(current.root,end=" ")

b1=BST()

b1.insert(1)
b1.insert(2)
b1.insert(3)

b1.search(1)
b1.search(2)

b1.minimum()
b1.maximum()

print("Height:",b1.height(b1.root))
print("Count:",b1.count(b1.root))

print("Inorder:",end=" ")
b1.inorder(b1.root)
