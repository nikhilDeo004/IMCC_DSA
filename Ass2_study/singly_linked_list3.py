class Node:
    def __init__(self,data):
        self.data=data
        self.next=None


class SLL:
    def __init__(self):
        self.head=None

    def is_empty(self):
        return self.head is None

    def insert_at_beginning(self,data)
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node

    def insert_at_end(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
        temp=self.head
        while temp:
            temp=temp.next
        temp.next=new_node

    def insert_at_position(self,data,pos):
        if pos==0:
            self.insert_at_beginning(data)
        temp=self.head
        for _ in range(pos-1):
            if temp is None:
                break
            temp=temp.next
        if temp is None:
            print("Out of range")
        new_node=Node(data)
        new_node.next=temp.next
        temp.next=new_node

    def search(self,key):
        temp,idx=self.head,0
        while temp:
            if temp.data==key:
                return idx
            temp=temp.next
            idx+=1
        return -1