"""
Question 7. Nearest Neighbor Classifier with L1 and L2 Distance
Training points: A(1, 1), B(4, 4), C(6, 1)
Test point: P(3, 2)
Compute L1 (Manhattan) and L2 (Euclidean) distances, then find nearest neighbor.
"""

import math


def manhattan_distance(p1, p2):
    """
    Computes the L1 (Manhattan) distance between two points.
    L1 = |x1 - x2| + |y1 - y2|
    
    Args:
        p1: First point as (x, y)
        p2: Second point as (x, y)
        
    Returns:
        The Manhattan distance
    """
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


def euclidean_distance(p1, p2):
    """
    Computes the L2 (Euclidean) distance between two points.
    L2 = sqrt((x1 - x2)^2 + (y1 - y2)^2)
    
    Args:
        p1: First point as (x, y)
        p2: Second point as (x, y)
        
    Returns:
        The Euclidean distance
    """
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)


# Define training points and test point
if __name__ == "__main__":
    # Training points
    A = (1, 1)
    B = (4, 4)
    C = (6, 1)
    training_points = {'A': A, 'B': B, 'C': C}
    
    # Test point
    P = (3, 2)
    
    # Compute L1 distances
    print("L1 (Manhattan) distances:")
    l1_distances = {}
    for name, point in training_points.items():
        dist = manhattan_distance(P, point)
        l1_distances[name] = dist
        print(f"  Distance from P to {name}: {dist}")
    
    # Compute L2 distances
    print("\nL2 (Euclidean) distances:")
    l2_distances = {}
    for name, point in training_points.items():
        dist = euclidean_distance(P, point)
        l2_distances[name] = dist
        print(f"  Distance from P to {name}: {dist:.4f}")
    
    # Find nearest neighbor (minimum distance)
    nearest_l1 = min(l1_distances, key=l1_distances.get)
    nearest_l2 = min(l2_distances, key=l2_distances.get)
    
    print(f"\nNearest neighbor under L1: {nearest_l1}")
    print(f"Nearest neighbor under L2: {nearest_l2}")
    
    # Check if both metrics give the same result
    if nearest_l1 == nearest_l2:
        print(f"\nNearest under both L1 and L2: {nearest_l1}")
    # Expected: Nearest under both L1 and L2: A
