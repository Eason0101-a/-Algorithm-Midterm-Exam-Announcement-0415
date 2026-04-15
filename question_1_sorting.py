"""
Question 1. Sorting - Bubble Sort
Write a Python function bubble_sort(arr) that sorts a list of integers 
in ascending order using Bubble Sort and returns the sorted list.
"""

def bubble_sort(arr):
    """
    Sorts a list of integers in ascending order using Bubble Sort.
    
    Args:
        arr: A list of integers
        
    Returns:
        The sorted list in ascending order
    """
    n = len(arr)
    # Traverse through all array elements
    for i in range(n):
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Traverse the array from 0 to n-i-1
            # Swap if the element found is greater than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# Test with the given array
if __name__ == "__main__":
    arr = [5, 1, 4, 2, 8]
    result = bubble_sort(arr)
    print(result)  # Expected: [1, 2, 4, 5, 8]
