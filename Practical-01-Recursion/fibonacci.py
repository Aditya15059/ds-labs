"""FIBONACCI SERIES USING RECURSION
Theory: F(0)=0, F(1)=1; every later term is F(n-1)+F(n-2).
Algorithm: use those two base cases, otherwise make two recursive calls;
print F(i) for i from 0 to terms-1.
Complexity: one F(k) call is O(2^k) upper bound (tighter O(phi^k));
stack space O(k). Printing n terms is O(2^n) upper bound.
"""
def fibonacci(n):
    if n == 0: return 0
    if n == 1: return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

if __name__ == "__main__":
    n = int(input("Enter the number of terms: "))
    if n <= 0: print("Please enter a positive number.")
    else:
        print("Fibonacci Series:")
        for i in range(n): print(fibonacci(i), end=" ")
        print()
