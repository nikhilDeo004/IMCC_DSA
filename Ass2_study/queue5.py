class Node:
    def __init__(self,val):
        self.val=val
        self.right=None

class Queue:
    def __init__(self):
        self.front=None
        self.rear=None
        self.size=0

    def is_empty(self):
        return self.front is None

    def enqueue(self,val):
        new_node=Node(val)
        if self.front is None:
            self.front=self.rear=new_node
        self.rear.right=new_node
        self.rear=new_node

    def dequeue(self):
        if self.front==self.rear:
            
