r"""
Question 4. Tree Construction and Search
Define a simple binary tree node class in Python. Construct a tree and 
write a function to search for a value using DFS.
Tree structure:
        5 
       /  \ 
      3   8 
     / \     \ 
    2   4   7  
"""

class TreeNode:
    """A simple binary tree node class."""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def dfs_search(root, target):
    """
    Searches for a target value in a binary tree using Depth-First Search (DFS).
    
    Args:
        root: The root node of the binary tree
        target: The value to search for
        
    Returns:
        True if the target is found, False otherwise
    """
    # Base case: if root is None, the value is not found
    if root is None:
        return False
    
    # Check if current node's value matches the target
    if root.value == target:
        return True
    
    # Recursively search in the left subtree
    if dfs_search(root.left, target):
        return True
    
    # Recursively search in the right subtree
    if dfs_search(root.right, target):
        return True
    
    # If not found in any subtree, return False
    return False


# Construct the tree
if __name__ == "__main__":
    # Create nodes
    root = TreeNode(5)
    root.left = TreeNode(3)
    root.right = TreeNode(8)
    root.left.left = TreeNode(2)
    root.left.right = TreeNode(4)
    root.right.right = TreeNode(7)
    
    # Search for value 7
    target = 7
    if dfs_search(root, target):
        print("Found")  # Expected: Found
    else:
        print("Not Found")
