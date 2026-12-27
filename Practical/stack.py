class Node:
    def __init__(self,data):
        self.data=data 
        self.right=None

class stack:
    def __init__(self):
        self.top=None

    def insert(self,data):
        new_node=Node(data)
        if self.top is None:
            self.top=new_node
        else:
            new_node.right=self.top
            self.top=new_node
            
    def display(self):
        temp=self.top
        while temp:
            print(temp.data,end=" - ")
            temp=temp.right
        print("None")

s=stack()
s.insert(1)
s.insert(2)
s.insert(3)
s.display()