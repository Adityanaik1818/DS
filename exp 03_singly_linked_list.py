# Practical 3: Singly Linked List Operations

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def insert_at_beginning(head, value):
    new_node = Node(value)
    new_node.next = head
    return new_node


def insert_at_end(head, value):
    new_node = Node(value)
    if head is None:
        return new_node
    temp = head
    while temp.next is not None:
        temp = temp.next
    temp.next = new_node
    return head


def insert_at_position(head, value, pos):
    new_node = Node(value)
    if pos == 1:
        new_node.next = head
        return new_node
    temp = head
    for _ in range(pos - 2):
        if temp is None:
            print("Invalid position.")
            return head
        temp = temp.next
    if temp is None:
        print("Invalid position.")
        return head
    new_node.next = temp.next
    temp.next = new_node
    return head


def delete_from_beginning(head):
    if head is None:
        print("List is empty.")
        return head
    return head.next


def delete_from_end(head):
    if head is None:
        print("List is empty.")
        return head
    if head.next is None:
        return None
    temp = head
    while temp.next.next is not None:
        temp = temp.next
    temp.next = None
    return head


def delete_at_position(head, pos):
    if head is None:
        print("List is empty.")
        return head
    if pos == 1:
        return head.next
    temp = head
    for _ in range(pos - 2):
        if temp is None or temp.next is None:
            print("Invalid position.")
            return head
        temp = temp.next
    if temp is None or temp.next is None:
        print("Invalid position.")
        return head
    temp.next = temp.next.next
    return head


def traverse(head):
    if head is None:
        print("List is empty.")
        return
    temp = head
    while temp is not None:
        print(temp.data, end="")
        if temp.next is not None:
            print(" -> ", end="")
        temp = temp.next
    print(" -> None")


head = None
while True:
    print("\n----- Singly Linked List -----")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Insert at Position")
    print("4. Delete from Beginning")
    print("5. Delete from End")
    print("6. Delete at Position")
    print("7. Traverse")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        head = insert_at_beginning(head, value)
        print("Node inserted successfully.")
    elif choice == 2:
        value = int(input("Enter value: "))
        head = insert_at_end(head, value)
        print("Node inserted successfully.")
    elif choice == 3:
        value = int(input("Enter value: "))
        pos = int(input("Enter position: "))
        head = insert_at_position(head, value, pos)
        print("Node inserted successfully.")
    elif choice == 4:
        head = delete_from_beginning(head)
        print("Node deleted successfully.")
    elif choice == 5:
        head = delete_from_end(head)
        print("Node deleted successfully.")
    elif choice == 6:
        pos = int(input("Enter position: "))
        head = delete_at_position(head, pos)
        print("Node deleted successfully.")
    elif choice == 7:
        traverse(head)
    elif choice == 8:
        print("Program terminated!")
        break
    else:
        print("Invalid choice. Please try again.")
