"""FACTORIAL USING RECURSION
Theory: n! = n*(n-1)*...*1 and 0! = 1. Recursion solves a problem using a
smaller call; the base case stops the calls.
Algorithm: if n is 0 or 1 return 1; otherwise return n*factorial(n-1).
Complexity: Time O(n); auxiliary recursion stack O(n).
"""
def factorial(n):
    if n == 0 or n == 1: return 1
    return n * factorial(n - 1)

if __name__ == "__main__":
    n = int(input("Enter a number: "))
    if n < 0: print("Factorial is not defined for negative numbers.")
    else: print("Factorial of", n, "is:", factorial(n))
