"""
Question 2. Recurrence / Recursive Thinking - Factorial
Write a recursive Python function factorial(n) that returns n!.
Then print the value of factorial(5).
"""

def factorial(n):
    """
    Computes n! (n factorial) recursively.
    
    Args:
        n: A non-negative integer
        
    Returns:
        The factorial of n
    """
    # Base case: 0! = 1 and 1! = 1
    if n == 0 or n == 1:
        return 1
    # Recursive case: n! = n * (n-1)!
    else:
        return n * factorial(n - 1)


# Test with n = 5
if __name__ == "__main__":
    result = factorial(5)
    print(result)  # Expected: 120
