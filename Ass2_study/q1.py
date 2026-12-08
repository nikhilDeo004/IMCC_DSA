
class Node:
    def __init__(self, pid, name, quantity, price):
        self.pid = pid
        self.name = name
        self.quantity = quantity
        self.price = price
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # 1. Add Product
    def add_product(self, pid, name, quantity, price):
        new = Node(pid, name, quantity, price)

        if self.head is None:
            self.head = new
            return

        temp = self.head
        while temp.next is not None:
            temp = temp.next

        temp.next = new
        print("Product Added")

    # 2. Search Product
    def search_product(self, pid):
        temp = self.head

        while temp is not None:
            if temp.pid == pid:
                print("Product Found:", temp.name)
                return

            temp = temp.next

        print("Product Not Found")

    # 3. Update Quantity
    def update_quantity(self, pid, quantity):
        temp = self.head

        while temp is not None:
            if temp.pid == pid:
                temp.quantity = quantity
                print("Quantity Updated")
                return

            temp = temp.next

        print("Product Not Found")

    # 4. Delete Product
    def delete_product(self, pid):
        temp = self.head

        if self.head is None:
            print("List Empty")
            return

        if self.head.pid == pid:
            self.head = self.head.next
            print("Product Deleted")
            return

        while temp.next is not None:
            if temp.next.pid == pid:
                temp.next = temp.next.next
                print("Product Deleted")
                return

            temp = temp.next

        print("Product Not Found")

    # 5. Display All Products
    def display(self):
        temp = self.head

        if temp is None:
            print("List Empty")
            return

        while temp is not None:
            print(temp.pid, temp.name, temp.quantity, temp.price)
            temp = temp.next

    # 6. Highest Price Product
    def highest_price(self):
        if self.head is None:
            print("List Empty")
            return

        temp = self.head
        highest = temp

        while temp is not None:
            if temp.price > highest.price:
                highest = temp

            temp = temp.next

        print("Highest Price Product:", highest.name)
        print("Price:", highest.price)

    # 7. Products Below Quantity Limit
    def low_quantity(self, limit):
        temp = self.head

        while temp is not None:
            if temp.quantity < limit:
                print(temp.pid, temp.name, temp.quantity)

            temp = temp.next


# Main Program
ll = LinkedList()

ll.add_product(101, "Laptop", 10, 50000)
ll.add_product(102, "Mouse", 5, 500)
ll.add_product(103, "Keyboard", 2, 1000)
ll.add_product(104, "Monitor", 8, 12000)

print("\nAll Products:")
ll.display()

print("\nSearching:")
ll.search_product(102)

print("\nUpdating Quantity:")
ll.update_quantity(102, 20)

print("\nDeleting Product:")
ll.delete_product(103)

print("\nHighest Price:")
ll.highest_price()

print("\nLow Quantity Products:")
ll.low_quantity(6)
