
class Node:
    def __init__(self, val):
        self.val = val
        self.right = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    # Enqueue - Insert element at rear
    def enqueue(self, value):
        new_node = Node(value)

        if self.front is None:
            self.front = self.rear = new_node
        else:
            self.rear.right = new_node
            self.rear = new_node

        self.size += 1

    # Dequeue - Remove element from front
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
            return

        temp = self.front

        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.front = self.front.right

        self.size -= 1
        return temp.val

    # Peek - View front element
    def peek(self):
        if self.front is None:
            print("Queue is empty")
            return

        return self.front.val

    # Check empty
    def is_empty(self):
        return self.front is None

    # Display queue
    def display(self):
        if self.front is None:
            print("Queue is empty")
            return

        temp = self.front

        while temp is not None:
            print(temp.val, end=" -> ")
            temp = temp.right

        print("None")


# Main
q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()

print("Deleted:", q.dequeue())
print("Front:", q.peek())
print("Size:", q.size)

q.display()
