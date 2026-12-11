class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new_node

    def linear_search(self, key):
        temp = self.head
        position = 0

        while temp is not None:
            if temp.data == key:
                return position

            temp = temp.next
            position += 1

        return -1


ll = LinkedList()

ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(40)
ll.insert(50)

result = ll.linear_search(30)

if result != -1:
    print("Element found at position", result)
else:
    print("Element not found")
