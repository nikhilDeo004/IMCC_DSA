
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularSLL:
    def __init__(self):
        self.head = None

    # 1. Insert at Beginning
    def insert_beginning(self, data):
        new = Node(data)

        if self.head is None:
            self.head = new
            new.next = self.head
            return

        temp = self.head

        while temp.next != self.head:
            temp = temp.next

        new.next = self.head
        temp.next = new
        self.head = new

    # 2. Insert at End
    def insert_end(self, data):
        new = Node(data)

        if self.head is None:
            self.head = new
            new.next = self.head
            return

        temp = self.head

        while temp.next != self.head:
            temp = temp.next

        temp.next = new
        new.next = self.head

    # 3. Insert at Specific Position (1-based)
    def insert_position(self, data, pos):
        if pos < 1:
            print("Invalid position")
            return

        if pos == 1:
            self.insert_beginning(data)
            return

        new = Node(data)
        temp = self.head
        count = 1

        if temp is None:
            print("Invalid position")
            return

        while count < pos - 1 and temp.next != self.head:
            temp = temp.next
            count += 1

        if count != pos - 1:
            print("Invalid position")
            return

        new.next = temp.next
        temp.next = new

    # 4. Delete from Beginning
    def delete_beginning(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next == self.head:
            self.head = None
            return

        temp = self.head

        while temp.next != self.head:
            temp = temp.next

        self.head = self.head.next
        temp.next = self.head

    # 5. Delete from End
    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next == self.head:
            self.head = None
            return

        temp = self.head

        while temp.next.next != self.head:
            temp = temp.next

        temp.next = self.head

    # 6. Delete at Specific Position (1-based)
    def delete_position(self, pos):
        if self.head is None:
            print("List is empty")
            return

        if pos < 1:
            print("Invalid position")
            return

        if pos == 1:
            self.delete_beginning()
            return

        temp = self.head
        count = 1

        while count < pos - 1 and temp.next != self.head:
            temp = temp.next
            count += 1

        if count != pos - 1 or temp.next == self.head:
            print("Invalid position")
            return

        temp.next = temp.next.next

    # 7. Display
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while True:
            print(temp.data, end=" -> ")
            temp = temp.next

            if temp == self.head:
                break

        print("(HEAD)")

    # 8. Count Nodes
    def count(self):
        if self.head is None:
            return 0

        temp = self.head
        c = 0

        while True:
            c += 1
            temp = temp.next

            if temp == self.head:
                break

        return c

    # 9. Search
    def search(self, value):
        if self.head is None:
            return False

        temp = self.head

        while True:
            if temp.data == value:
                return True

            temp = temp.next

            if temp == self.head:
                break

        return False

    # 10. Reverse
    def reverse(self):
        if self.head is None or self.head.next == self.head:
            return

        prev = None
        curr = self.head

        while True:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

            if curr == self.head:
                break

        self.head.next = prev
        self.head = prev


# MAIN PROGRAM
c = CircularSLL()

c.insert_end(10)
c.insert_end(20)
c.insert_end(30)

print("Original List:")
c.display()

print("Count:", c.count())

print("Search 20:", c.search(20))

c.insert_beginning(5)
print("After inserting at beginning:")
c.display()

c.insert_end(40)
print("After inserting at end:")
c.display()

c.insert_position(25, 4)
print("After inserting at position 4:")
c.display()

c.delete_beginning()
print("After deleting beginning:")
c.display()

c.delete_end()
print("After deleting end:")
c.display()

c.delete_position(2)
print("After deleting position 2:")
c.display()

c.reverse()
print("After reversing:")
c.display()
