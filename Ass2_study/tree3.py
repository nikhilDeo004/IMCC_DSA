class Node:
    def __init__(self,data):
        self.left=None
        self.right=None
        self.data=data

class bst:
    def __init__(self):
        self.root=None

    def insert(self,data):
        new_node=Node(data)
        if self.root is None:
            self.root=new_node
            return
        temp=self.root
        while temp:
            if temp.data > data:
                if temp.left is None:
                    temp.left=new_node
                    return
                else:
                    temp=temp.next
            elif temp.data<data:
                if temp.right is None:
                    temp.right=new_node
                    return
                else:
                    temp=temp.right

    def search(self,key):
        temp=self.root
        while temp:
            if temp.data == key:
                return print("Key FOund")
            elif temp.data > key:
                temp=temp.left
            else:
                temp=temp.right
        return print("Not found")

    def minumum(self):
        temp=self.root
        if temp is None:
            return print("No node")
        while temp.left:
            temp=temp.left
        print(temp.data)

    def maximum(self):
        if self.root is None:
            return print("No node")
        temp=self.root
        while temp.right:
            temp=temp.right
        return print(temp.data)



b1=bst()
b1.insert(1)
b1.insert(2)
b1.search(2)
b1.minumum()
b1.maximum()

        