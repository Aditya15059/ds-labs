"""POWER OF A NUMBER USING RECURSION
Theory: x^n is x multiplied by itself n times; x^0=1 is the base case.
Algorithm: return 1 when n==0, otherwise return x*power(x,n-1).
Complexity: Time O(n); recursion-stack space O(n).
"""
def power(x, n):
    if n == 0: return 1
    return x * power(x, n - 1)

if __name__ == "__main__":
    x = float(input("Enter the base: "))
    n = int(input("Enter the exponent: "))
    if n < 0: print("Please enter a non-negative exponent.")
    else: print(x, "^", n, "=", power(x, n))
