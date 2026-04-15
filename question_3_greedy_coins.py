"""
Question 3. Greedy and Dynamic Programming
Given coin denominations [1, 5, 10, 25], write a greedy Python function 
min_coins(amount) that returns the minimum number of coins used for amount = 63.
Also print the selected coins in order from largest to smallest.
"""

def min_coins(amount, denominations=[1, 5, 10, 25]):
    """
    Finds the minimum number of coins and the coins used for a given amount.
    Uses a greedy approach: always use the largest coin denomination first.
    
    Args:
        amount: The target amount
        denominations: List of coin denominations (default: [1, 5, 10, 25])
        
    Returns:
        A tuple of (number of coins, list of coins used)
    """
    # Sort denominations in descending order for greedy approach
    coins_copy = sorted(denominations, reverse=True)
    coins_used = []
    remaining = amount
    
    # Greedy approach: use the largest coin as many times as possible
    for coin in coins_copy:
        while remaining >= coin:
            coins_used.append(coin)
            remaining -= coin
    
    return len(coins_used), coins_used


# Test with amount = 63
if __name__ == "__main__":
    num_coins, selected_coins = min_coins(63)
    print(f"{num_coins} coins; {selected_coins}")
    # Expected: 6 coins; [25, 25, 10, 1, 1, 1]
