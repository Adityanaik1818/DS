Practical: 1

Aim: To understand the concept of recursion and implement recursive functions in Python.

Theory:
Recursion: Recursion is a programming technique in which a function calls itself to solve a problem. A recursive function contains two main parts:
1. Base Case: The condition that stops the recursive function.
2. Recursive Case: The part where the function calls itself with a smaller input.
1. Factorial Using Recursion

Algorithm:
1. Start.
2. Read an integer n.
3. Define a recursive function factorial(n).
4. If n == 0 or n == 1, return 1.
5. Otherwise, return n * factorial(n-1).
6. Check whether the number is negative.
7. If negative, display an appropriate message.
8. Otherwise, calculate and display the factorial.
9. Stop.
  
Program:
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

n = int(input("Enter a number: "))

if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print("Factorial of", n, "is:", factorial(n))
  

2. Fibonacci Series Using Recursion

Algorithm:
1. Start.
2. Read the number of terms n.
3. Define a recursive function fibonacci(n).
4. If n == 0, return 0.
5. If n == 1, return 1.
6. Otherwise, return fibonacci(n-1) + fibonacci(n-2).
7. Call the function for each term from 0 to n-1.
8. Display the Fibonacci series.
9. Stop.

Program:
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

n = int(input("Enter the number of terms: "))

if n <= 0:
    print("Please enter a positive number.")
else:
    print("Fibonacci Series:")
    for i in range(n):
        print(fibonacci(i), end=" ")


3. Power of a Number Using Recursion
Algorithm:
1. Start.
2. Read the base x.
3. Read the exponent n.
4. Define a recursive function power(x, n).
5. If n == 0, return 1.
6. Otherwise, return x * power(x, n-1).
7. Check whether the exponent is negative.
8. If negative, display an appropriate message.
9. Otherwise, calculate and display the result.
10. Stop.
  
Program:
def power(x, n):
    if n == 0:
        return 1
    else:
        return x * power(x, n - 1)

x = float(input("Enter the base: "))
n = int(input("Enter the exponent: "))

if n < 0:
    print("Please enter a non-negative exponent.")
else:
    print(x, "^", n, "=", power(x, n))
