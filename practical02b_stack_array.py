2. Stack Implementation Using Array

Algorithm 1: PUSH
Purpose: To insert an element into the stack.
1. Start.
2. Check if TOP == MAX - 1.
3. If yes, display "Stack Overflow".
4. Otherwise, increment TOP by 1.
5. Set STACK[TOP] = ITEM.
6. Display "Element inserted successfully".
7. Stop.

Algorithm 2: POP
Purpose: To remove the top element from the stack.
1. Start.
2. Check if TOP == -1.
3. If yes, display "Stack Underflow".
4. Otherwise, store STACK[TOP] in ITEM.
5. Decrement TOP by 1.
6. Display the deleted element.
7. Stop.
  
Algorithm 3: PEEK
Purpose: To view the top element without removing it.
1. Start.
2. Check if TOP == -1.
3. If yes, display "Stack is empty".
4. Otherwise, display STACK[TOP].
5. Do not modify TOP.
6. Stop.

Algorithm 4: DISPLAY
Purpose: To display all elements of the stack.
1. Start.
2. Check if TOP == -1.
3. If yes, display "Stack is empty".
4. Otherwise, set i = TOP.
5. Repeat while i >= 0.
   - Display STACK[i].
   - Decrement i by 1.
6. Stop.

Program: Stack Implementation Using Array
# Stack Implementation using Array (Python List)

MAX = 5
stack = [None] * MAX
top = -1

# Function for PUSH operation
def push(stack, top, max_size, item):
    if top == max_size - 1:
        print("Stack Overflow")
    else:
        top = top + 1
        stack[top] = item
        print("Element inserted successfully")
    return top

# Function for POP operation
def pop(stack, top):
    if top == -1:
        print("Stack Underflow")
    else:
        item = stack[top]
        stack[top] = None
        top = top - 1
        print("Deleted element:", item)
    return top

# Function for PEEK operation
def peek(stack, top):
    if top == -1:
        print("Stack is empty")
    else:
        print("Top element:", stack[top])

# Function for DISPLAY operation
def display(stack, top):
    if top == -1:
        print("Stack is empty")
    else:
        print("Stack elements:")
        i = top
        while i >= 0:
            print(stack[i])
            i = i - 1

# Main program
while True:
    print("\n----- STACK MENU -----")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            item = int(input("Enter element to insert: "))
            top = push(stack, top, MAX, item)

        case 2:
            top = pop(stack, top)

        case 3:
            peek(stack, top)

        case 4:
            display(stack, top)

        case 5:
            print("Program terminated.")
            break

        case _:
            print("Invalid choice! Please try again.")
