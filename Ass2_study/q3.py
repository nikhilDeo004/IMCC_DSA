
class Node:
    def __init__(self, pid, name, priority):
        self.pid = pid
        self.name = name
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

    # 1. Add Patient (Enqueue)
    def enqueue(self, pid, name, priority):
        new = Node(pid, name, priority)

        if self.front is None or priority < self.front.priority:
            new.next = self.front
            self.front = new
            print("Patient Added")
            return

        temp = self.front

        while temp.next is not None and temp.next.priority <= priority:
            temp = temp.next

        new.next = temp.next
        temp.next = new

        print("Patient Added")

    # 2. Display Next Patient
    def display_next(self):
        if self.front is None:
            print("Queue Empty")
            return

        print("Next Patient:")
        print(self.front.pid, self.front.name, self.front.priority)

    # 3. Remove Patient (Dequeue)
    def dequeue(self):
        if self.front is None:
            print("Queue Empty")
            return

        print("Treated Patient:", self.front.name)
        self.front = self.front.next

    # 4. Display All Patients
    def display_all(self):
        if self.front is None:
            print("Queue Empty")
            return

        temp = self.front

        while temp is not None:
            print(temp.pid, temp.name, temp.priority)
            temp = temp.next


# Main Program
q = PriorityQueue()

q.enqueue(101, "Rahul", 3)
q.enqueue(102, "Amit", 1)
q.enqueue(103, "Sneha", 2)
q.enqueue(104, "Rohan", 1)

print("\nAll Waiting Patients:")
q.display_all()

print("\nNext Patient:")
q.display_next()

print("\nAfter Treatment:")
q.dequeue()

print("\nUpdated Waiting List:")
q.display_all()
