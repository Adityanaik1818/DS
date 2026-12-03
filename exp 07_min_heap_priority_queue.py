Aim: To implement a Min Heap in Python and use it to build a Priority Queue for a task-scheduling scenario, where tasks with higher priority are executed before tasks with lower priority.

  Theory
A Min Heap is a complete binary tree in which the parent node is always smaller than or equal to its child nodes. The smallest element is always stored at the root.

A Priority Queue is a data structure in which elements are processed according to their priority instead of their insertion order.

In this practical, a Min Heap is used to manage tasks according to their priority.

Main operations:
1. Insert: Adds a new element into the Min Heap.
2. Delete Minimum: Removes the smallest element from the heap.
3. Heapify-Up: Moves an element upward to maintain the Min Heap property.
4. Heapify-Down: Moves an element downward to maintain the Min Heap property.
5. Add Task: Adds a task with its priority.
6. Execute Task: Executes the task with the highest priority.
7. Display Tasks: Displays all pending tasks in priority order.


# Min Heap and Priority Queue for Task Scheduling

class MinHeap:
    def __init__(self):
        self.heap = []

    # Insert an element into Min Heap
    def insert(self, item):
        self.heap.append(item)
        i = len(self.heap) - 1

        # Heapify-up
        while i > 0:
            parent = (i - 1) // 2

            if self.heap[parent] <= self.heap[i]:
                break

            self.heap[parent], self.heap[i] = (
                self.heap[i], self.heap[parent]
            )
            i = parent

    # Delete minimum element
    def delete_min(self):
        if len(self.heap) == 0:
            return None

        minimum = self.heap[0]
        last = self.heap.pop()

        if len(self.heap) > 0:
            self.heap[0] = last
            self.heapify_down(0)

        return minimum

    # Heapify-down
    def heapify_down(self, i):
        size = len(self.heap)

        while True:
            smallest = i
            left = 2 * i + 1
            right = 2 * i + 2

            if (left < size and
                    self.heap[left] < self.heap[smallest]):
                smallest = left

            if (right < size and
                    self.heap[right] < self.heap[smallest]):
                smallest = right

            if smallest == i:
                break

            self.heap[i], self.heap[smallest] = (
                self.heap[smallest], self.heap[i]
            )
            i = smallest

    def is_empty(self):
        return len(self.heap) == 0


class PriorityQueue:
    def __init__(self):
        self.min_heap = MinHeap()
        self.order = 0

    # Add a task with priority
    def add_task(self, task, priority):
        self.order += 1

        entry = (priority, self.order, task)
        self.min_heap.insert(entry)

        print("Task added successfully.")

    # Execute highest-priority task
    def execute_task(self):
        entry = self.min_heap.delete_min()

        if entry is None:
            print("No tasks scheduled.")
        else:
            priority, order, task = entry
            print("Executing task:", task)
            print("Priority:", priority)

    # Display pending tasks
    def display_tasks(self):
        if self.min_heap.is_empty():
            print("No tasks scheduled.")
            return

        print("\nPending Tasks (Execution Order):")

        tasks = sorted(self.min_heap.heap)

        for priority, order, task in tasks:
            print("Task:", task, "| Priority:", priority)


# Menu-driven program
pq = PriorityQueue()

while True:
    print("\n--- PRIORITY QUEUE MENU ---")
    print("1. Add Task")
    print("2. Execute Highest-Priority Task")
    print("3. Display Pending Tasks")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task name: ")

        try:
            priority = int(input("Enter priority (1 = highest): "))

            if priority < 1:
                print("Priority must be 1 or greater.")
            else:
                pq.add_task(task, priority)

        except ValueError:
            print("Please enter a valid integer priority.")

    elif choice == "2":
        pq.execute_task()

    elif choice == "3":
        pq.display_tasks()

    elif choice == "4":
        print("Scheduler terminated.")
        break

    else:
        print("Invalid choice. Please try again.")
