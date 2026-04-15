"""
Question 5. Stack and Queue
Use Python lists (or collections.deque for the queue) to simulate operations.
Stack: push 10, push 20, pop, push 30, then print the final stack.
Queue: enqueue 10, enqueue 20, dequeue, enqueue 30, then print the final queue.
"""

from collections import deque


def simulate_stack():
    """
    Simulates stack operations: push 10, push 20, pop, push 30.
    Returns the final stack.
    """
    stack = []
    
    # Push 10
    stack.append(10)
    
    # Push 20
    stack.append(20)
    
    # Pop
    stack.pop()
    
    # Push 30
    stack.append(30)
    
    return stack


def simulate_queue():
    """
    Simulates queue operations: enqueue 10, enqueue 20, dequeue, enqueue 30.
    Returns the final queue.
    """
    queue = deque()
    
    # Enqueue 10
    queue.append(10)
    
    # Enqueue 20
    queue.append(20)
    
    # Dequeue
    queue.popleft()
    
    # Enqueue 30
    queue.append(30)
    
    return list(queue)


# Test stack and queue operations
if __name__ == "__main__":
    final_stack = simulate_stack()
    final_queue = simulate_queue()
    
    print(f"Stack: {final_stack}; Queue: {final_queue}")
    # Expected: Stack: [10, 30]; Queue: [20, 30]
