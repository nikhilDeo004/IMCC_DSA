class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class SinglyLinkedList:
    def __init__(self,values=None):
        self.head=None
        if values:
            self.create