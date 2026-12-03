2. Circular Queue Using Array

Algorithm 1: Enqueue
Purpose: To insert an element into the circular queue.
1. Start.
2. If (REAR + 1) % MAX == FRONT, display "Queue Overflow" and stop.
3. If FRONT == -1, set FRONT = 0 and REAR = 0.
4. Otherwise, set REAR = (REAR + 1) % MAX.
5. Set QUEUE[REAR] = VALUE.
6. Stop.

Algorithm 2: Dequeue
Purpose: To remove the front element from the circular queue.
1. Start.
2. If FRONT == -1, display "Queue Underflow" and stop.
3. Store QUEUE[FRONT] in VALUE.
4. If FRONT == REAR, set FRONT = -1 and REAR = -1.
5. Otherwise, set FRONT = (FRONT + 1) % MAX.
6. Display the deleted value.
7. Stop.

Algorithm 3: Peek
Purpose: To display the front element without removing it.
1. Start.
2. If FRONT == -1, display "Queue is Empty" and stop.
3. Display QUEUE[FRONT].
4. Stop.
  
Algorithm 4: Display
Purpose: To display all elements from front to rear.
1. Start.
2. If FRONT == -1, display "Queue is Empty" and stop.
3. Set i = FRONT.
4. Repeat:
   - Display QUEUE[i].
   - If i == REAR, exit the loop.
   - Set i = (i + 1) % MAX.
5. Stop.
