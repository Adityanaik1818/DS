Aim: To perform array operations and implement a stack using an array in Python.

Theory
An Array is a linear data structure used to store multiple elements of the same type or different types in an ordered manner. Each element can be accessed using its index.

The basic array operations are:
1. Traversal: Visiting each element of the array one by one.
2. Insertion: Adding a new element at a specified position.
3. Deletion: Removing an element from a specified position.
4. Display: Showing all elements of the array.
Stack: A stack is a linear data structure that follows the LIFO (Last In, First Out) principle. It means the element inserted last is removed first.

The basic stack operations are:
1. Push: Insert an element into the stack.
2. Pop: Remove the top element from the stack.
3. Peek: Display the top element without removing it.
4. Display: Show all elements present in the stack.
1. Array Operations

Algorithm 1: Array Traversal
1. Start.
2. Read the array arr.
3. Repeat for i = 0 to len(arr) - 1.
4. Display arr[i].
5. Stop.

Algorithm 2: Array Insertion
1. Start.
2. Read the element to be inserted.
3. Read the position where the element is to be inserted.
4. Check whether the position is valid (0 ≤ position ≤ len(arr)).
5. If the position is invalid, display "Invalid position".
6. Otherwise, add one extra space to the array.
7. Shift all elements one position to the right.
8. Insert the new element at the given position.
9. Display "Element inserted successfully."
10. Stop.

Algorithm 3: Array Deletion
1. Start.
2. Read the position of the element to be deleted.
3. Check whether the position is valid (0 ≤ position < len(arr)).
4. If the position is invalid, display "Invalid position".
5. Otherwise, shift all elements after the given position one position to the left.
6. Remove the last element from the array.
7. Display "Element deleted successfully."
8. Stop.

Algorithm 4: Array Display
1. Start.
2. Read the array arr.
3. Traverse the array from the first element to the last element.
4. Display each element of the array.
5. Stop.

# Practical 2A: Array Operations in Python

arr = [10, 20, 30, 40, 50]

while True:
    print("\n==== ARRAY OPERATIONS ====")
    print("1. Traversal")
    print("2. Insertion")
    print("3. Deletion")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            print("Array elements:", end=" ")
            for i in range(len(arr)):
                print(arr[i], end=" ")
            print()

        case 2:
            element = int(input("Enter element to insert: "))
            position = int(input("Enter position: "))
            if position < 0 or position > len(arr):
                print("Invalid position!")
            else:
                arr.append(0)
                for i in range(len(arr) - 1, position, -1):
                    arr[i] = arr[i - 1]
                arr[position] = element
                print("Element inserted successfully.")

        case 3:
            position = int(input("Enter position to delete: "))
            if position < 0 or position >= len(arr):
                print("Invalid position!")
            else:
                for i in range(position, len(arr) - 1):
                    arr[i] = arr[i + 1]
                arr = arr[:len(arr) - 1]
                print("Element deleted successfully.")

        case 4:
            print("Array:", arr)

        case 5:
            print("Program terminated.")
            break

        case _:
            print("Invalid choice.")
