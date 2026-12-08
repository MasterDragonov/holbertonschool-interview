#!/usr/bin/python3
"""
Module for finding the fewest number of coins needed to make a given total.
"""


def makeChange(coins, total):
    """
    Determines the fewest number of coins needed to meet a given total.

    Args:
        coins (list of int): Available coin denominations.
        total (int): Target amount to meet.

    Returns:
        int: Fewest number of coins needed, or -1 if total cannot be met.
    """
    if total <= 0:
        return 0

    if not coins:
        return -1

    # Initialize DP array with a value larger than any possible coin count
    dp = [total + 1] * (total + 1)
    dp[0] = 0

    for coin in coins:
        for amount in range(coin, total + 1):
            if dp[amount - coin] + 1 < dp[amount]:
                dp[amount] = dp[amount - coin] + 1

    return dp[total] if dp[total] <= total else -1
