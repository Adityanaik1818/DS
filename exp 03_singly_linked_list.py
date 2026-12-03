# Practical 3: Singly Linked List Operations

Aim: To develop a Python program to create, traverse, insert, and delete nodes in a singly linked list.
    
Theory
    
A Singly Linked List is a linear data structure in which elements are stored in nodes. Each node contains two parts:
1. Data: Stores the value of the node.
2. Next: Stores the address/reference of the next node.
The first node is called the Head, and the last node points to None.

Basic operations of a singly linked list:

1. Insertion: Adding a new node to the linked list.
2. Deletion: Removing an existing node from the linked list.
3. Traversal: Visiting and displaying each node.
4. Creation: Creating nodes and connecting them using links.
    
Algorithm
    
1. Insert at Beginning
1. Start.
2. Create a new node NEW.
3. Store VALUE in the new node.
4. Set NEW.next = HEAD.
5. Set HEAD = NEW.
6. Stop.

2. Insert at End
1. Start.
2. Create a new node NEW.
3. Store VALUE in the new node.
4. Set NEW.next = None.
5. If HEAD == None, set HEAD = NEW and go to Step 9.
6. Set TEMP = HEAD.
7. Repeat while TEMP.next != None, move TEMP to the next node.
8. Set TEMP.next = NEW.
9. Stop.

3. Insert at Position
1. Start.
2. Create a new node NEW.
3. Store VALUE in the new node.
4. If pos == 1, set NEW.next = HEAD and HEAD = NEW.
5. Otherwise, set TEMP = HEAD.
6. Traverse to the node at position (pos - 1).
7. Set NEW.next = TEMP.next.
8. Set TEMP.next = NEW.
9. Stop.

4. Delete from Beginning
1. Start.
2. If HEAD == None, display "List is empty".
3. Otherwise, set TEMP = HEAD.
4. Set HEAD = HEAD.next.
5. Remove the reference to the deleted node.
6. Stop.
5. Delete from End

1. Start.
2. If HEAD == None, display "List is empty".
3. If HEAD.next == None, set HEAD = None and stop.
4. Set TEMP = HEAD.
5. Repeat while TEMP.next.next != None, move TEMP to the next node.
6. Set TEMP.next = None.
7. Stop.
6. Delete at Position

1. Start.
2. If HEAD == None, display "List is empty".
3. If pos == 1, set HEAD = HEAD.next and stop.
4. Set TEMP = HEAD.
5. Traverse until the node at position (pos - 1) is reached.
6. Set TEMP.next = TEMP.next.next.
7. Stop.

7. Traverse Linked List
1. Start.
2. If HEAD == None, display "List is empty".
3. Otherwise, set TEMP = HEAD.
4. Repeat while TEMP != None.
5. Display TEMP.data.
6. Move TEMP to the next node.
7. Stop when TEMP == None.

    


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
