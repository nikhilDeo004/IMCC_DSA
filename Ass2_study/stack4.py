class Node:
    def __init__(self,data):
        self.data=data
        self.right=None

class stack:
    def __init__(self):
        self.top=None
        self.size=0

    def push(self,data):
        new_node=Node(data)
        if self.top == None:
            self.top=new_node
        else:
            new_node.right=self.top
            self.top=new_node
            self.size+=1

    def pop(self):
        if self.top == None:
            return print("Stack is empty")
        else:
            val=self.top.data
            self.top=self.top.right
            return print(val)

    def display(self):
        temp=self.top
        while temp:
            print(temp.data,end=" -> ")
            temp=temp.right
        print("None")


s1=stack()
s1.push(10)
s1.push(20)
s1.display()

s1.pop()
s1.display()