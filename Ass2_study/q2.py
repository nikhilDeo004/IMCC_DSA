
class Node:
    def __init__(self, ticket_id):
        self.ticket_id = ticket_id
        self.next = None


class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    # 1. Push Ticket
    def push(self, ticket_id):
        new = Node(ticket_id)

        new.next = self.top
        self.top = new
        self.size += 1

        print("Ticket Booked")

    # 2. Display All Tickets
    def display(self):
        temp = self.top

        if temp is None:
            print("Stack Empty")
            return

        while temp is not None:
            print(temp.ticket_id)
            temp = temp.next

    # 3 & 4. Cancel and Display Latest Ticket
    def pop(self):
        if self.top is None:
            print("No Tickets Available")
            return

        cancelled = self.top.ticket_id
        self.top = self.top.next
        self.size -= 1

        print("Cancelled Ticket:", cancelled)

    # 5. Search Ticket
    def search(self, ticket_id):
        temp = self.top

        while temp is not None:
            if temp.ticket_id == ticket_id:
                print("Ticket Found")
                return

            temp = temp.next

        print("Ticket Not Found")

    # 6. Count Total Tickets
    def count(self):
        print("Total Booked Tickets:", self.size)


# Main Program
s = Stack()

s.push(101)
s.push(102)
s.push(103)
s.push(104)

print("\nAll Booked Tickets:")
s.display()

print("\nCancel Latest Ticket:")
s.pop()

print("\nSearch Ticket:")
s.search(102)

print("\nTotal Tickets:")
s.count()

print("\nRemaining Tickets:")
s.display()
