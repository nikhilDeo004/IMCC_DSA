class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None

class DLL:
    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0

    def insert_at_pos(self,value,pos):
        new_node=Node(value)
        if self.head is None:
            self.head = self.tail = new_node
        temp=self.head
        


