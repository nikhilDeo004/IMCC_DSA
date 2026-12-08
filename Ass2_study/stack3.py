class Node:
    def __init__(self,val):
        self.val=val
        self.right=None

class Stack:
    def __init__(self):
        self.top=None
        self.size=0

    def push(self,val):
        new_node=Node(val)
        new_node.right=self.top
        self.top=new_node
        self.size+=1

    def pop(self):
        val=self.top.val
        self.top=self.top.right
        self.size-=1
        return val

    def peek(self):
        val=self.top.val
        return val

    def get_size(self):
        return self.size

    def show(self):
        cur=self.top
        while cur:
            print(cur.val,end="->")
            cur=cur.right
        print("None")

    def search(self,d):
        temp=self.top
        while temp:
            if temp.data==d:
                print("Yes present")
                return
            else:
                temp=temp.right
        print("Not found")

    def is_empty(self):
        if self.top.val is None:
            print("Yes empty ")

    def clear(self):
        self.top=None
        self.size=0
        print("EMptied")

    def display_bottom(self):
        temp=self.top
        while temp.right is not None:
            temp.pop()
        print(temp.val)

    def reverse(self):
        temp=self.top
        