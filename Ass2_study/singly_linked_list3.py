class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class sll:
    def __init__(self):
        self.head = None

    def insert(self, data):
        """Add a node to the end of the list."""
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.next = new_node

    def insert_at_last(self, data):
        """Also adds a node to the end of the list."""
        self.insert(data)

    def delete_first(self):
        if self.head is not None:
            self.head = self.head.next

    def display(self):
        if self.head is None:
            print("No list")
            return

        temp = self.head
        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    def search(self, key):
        temp = self.head
        while temp is not None:
            if temp.data == key:
                print("Found")
                return
            temp = temp.next
        print("Not found")


n1 = sll()
n1.insert(1)
n1.insert(2)
n1.display()

print()
n1.insert_at_last(50)
n1.display()

print()
n1.search(50)

n1.delete_first()
n1.display()

n1.insert(1)
n1.insert(2)
n1.display()