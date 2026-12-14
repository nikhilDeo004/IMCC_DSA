
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None


class LinkedList:
    def __init__(self):
        self.head=None

    def insert(self,data):
        new_node=Node(data)

        if self.head is None:
            self.head=new_node
            return

        temp=self.head

        while temp.next is not None:
            temp=temp.next

        temp.next=new_node

    def binary(self,key):
        start=self.head
        end=None
        while start!=end:
            middle=start
            temp=start
            count=0
            while temp!=end:
                count+=1
                temp=temp.next
            if middle.data==key:
                return True
            elif middle.data<key:
                start=middle.next
            else:
                end=middle
        return False


# Main Program

ll=LinkedList()

ll.insert(5)
ll.insert(10)
ll.insert(15)
ll.insert(20)
ll.insert(25)
ll.insert(30)
ll.insert(35)
ll.insert(40)
ll.insert(45)

key=35

if ll.binary_search(key):
    print("Element found")
else:
    print("Element not found")
