"""
Question 6. Linked List
Define a singly linked list node class in Python. Create a linked list 
with values 1 -> 2 -> 3 -> 4, traverse it, and print all values in one 
line separated by spaces.
"""

class LinkedListNode:
    """A singly linked list node class."""
    def __init__(self, value):
        self.value = value
        self.next = None


def traverse_linked_list(head):
    """
    Traverses a singly linked list and prints all values separated by spaces.
    
    Args:
        head: The head node of the linked list
    """
    values = []
    current = head
    
    # Traverse the linked list
    while current is not None:
        values.append(str(current.value))
        current = current.next
    
    # Print values separated by spaces
    print(" ".join(values))


# Create a linked list with values 1 -> 2 -> 3 -> 4
if __name__ == "__main__":
    # Create nodes
    head = LinkedListNode(1)
    head.next = LinkedListNode(2)
    head.next.next = LinkedListNode(3)
    head.next.next.next = LinkedListNode(4)
    
    # Traverse and print
    traverse_linked_list(head)
    # Expected: 1 2 3 4
