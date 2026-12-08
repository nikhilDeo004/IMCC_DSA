
class Node:
    def __init__(self, value, priority):
        self.value = value
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

    # Insert according to priority
    def enqueue(self, value, priority):
        new_node = Node(value, priority)

        if self.front is None:
            self.front = new_node

        elif priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node

        else:
            temp = self.front

            while temp.next is not None and temp.next.priority <= priority:
                temp = temp.next

            new_node.next = temp.next
            temp.next = new_node

    # Remove highest priority element
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
            return

        val = self.front
        self.front = self.front.next
        return val.value

    # View highest priority element
    def peek(self):
        if self.front is None:
            print("Queue is empty")
            return

        return self.front.value

    # Display queue
    def display(self):
        temp = self.front

        while temp is not None:
            print(temp.value, "(", temp.priority, ")", end=" -> ")
            temp = temp.next

        print("None")

    # Count elements
    def count(self):
        temp = self.front
        c = 0

        while temp is not None:
            c += 1
            temp = temp.next

        return print(c)


# Main program
pq = PriorityQueue()

pq.enqueue("A", 3)
pq.enqueue("B", 1)
pq.enqueue("C", 2)
pq.enqueue("D", 1)

pq.display()

print("Deleted:", pq.dequeue())
print("Highest Priority:", pq.peek())
print("Total Elements:", pq.count())

pq.display()
