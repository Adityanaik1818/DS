Aim: To implement a queue using an array and perform Enqueue and Dequeue operations.
  
Theory
A Queue is a linear data structure that follows the FIFO (First In, First Out) principle. It means the element inserted first is removed first.

A queue has two main pointers:
1. FRONT: Points to the first element of the queue.
2. REAR: Points to the last element of the queue.

Basic operations of a queue:
1. Enqueue: Inserts an element at the rear of the queue.
2. Dequeue: Removes an element from the front of the queue.
3. Peek: Displays the front element without removing it.
4. Display: Displays all elements of the queue.

There are two types of queues implemented in this practical:

1. Simple Queue: A linear queue in which insertion takes place at the rear and deletion takes place at the front.

2. Circular Queue: A queue in which the last position is connected to the first position. It reuses empty spaces created after deletion.
1. Simple Queue Using Array

Algorithm 1: Enqueue
Purpose: To insert an element at the rear of the queue.
1. Start.
2. Check if REAR == MAX - 1.
3. If true, display "Queue Overflow".
4. If FRONT == -1, set FRONT = 0.
5. Increment REAR by 1.
6. Store VALUE in QUEUE[REAR].
7. Stop.

Algorithm 2: Dequeue
Purpose: To remove an element from the front of the queue.
1. Start.
2. Check if FRONT == -1 or FRONT > REAR.
3. If true, display "Queue Underflow".
4. Otherwise, store QUEUE[FRONT] in VALUE.
5. Increment FRONT by 1.
6. Display the deleted element.
7. Stop.
  
Algorithm 3: Peek
Purpose: To view the front element without removing it.
1. Start.
2. Check if FRONT == -1 or FRONT > REAR.
3. If true, display "Queue is Empty".
4. Otherwise, display QUEUE[FRONT].
5. Stop.

Algorithm 4: Display
Purpose: To display all elements from front to rear.
1. Start.
2. Check if FRONT == -1 or FRONT > REAR.
3. If true, display "Queue is Empty".
4. Otherwise, set i = FRONT.
5. Repeat while i <= REAR.
   - Display QUEUE[i].
   - Increment i by 1.
6. Stop.

# Practical 4A: Simple Queue Implementation Using Array

MAX = 5
queue = [None] * MAX
front = -1
rear = -1


def enqueue(value):
    global front, rear
    if rear == MAX - 1:
        print("Queue Overflow!")
        return
    if front == -1:
        front = 0
    rear += 1
    queue[rear] = value
    print(value, "inserted into the queue.")


def dequeue():
    global front, rear
    if front == -1 or front > rear:
        print("Queue Underflow!")
        return
    value = queue[front]
    print(value, "deleted from the queue.")
    front += 1
    if front > rear:
        front = -1
        rear = -1


def peek():
    if front == -1 or front > rear:
        print("Queue is Empty")
    else:
        print("Front element:", queue[front])


def display():
    if front == -1 or front > rear:
        print("Queue is Empty")
        return
    print("Queue elements:", end=" ")
    i = front
    while i <= rear:
        print(queue[i], end=" ")
        i += 1
    print()


while True:
    print("\n--- QUEUE MENU ---")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        val = int(input("Enter value to insert: "))
        enqueue(val)
    elif choice == 2:
        dequeue()
    elif choice == 3:
        peek()
    elif choice == 4:
        display()
    elif choice == 5:
        print("Program terminated.")
        break
    else:
        print("Invalid choice. Please try again.")
