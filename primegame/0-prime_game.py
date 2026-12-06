#!/usr/bin/python3
"""Prime Game module."""


def isWinner(x, nums):
    """Determine the winner of the Prime Game across x rounds."""
    if not nums or x <= 0:
        return None

    max_n = max(nums)
    if max_n < 2:
        return "Ben"

    # Sieve of Eratosthenes to find all primes up to max_n
    is_prime = [True] * (max_n + 1)
    is_prime[0] = False
    is_prime[1] = False

    p = 2
    while p * p <= max_n:
        if is_prime[p]:
            for multiple in range(p * p, max_n + 1, p):
                is_prime[multiple] = False
        p += 1

    # Prefix sum array: prime_count[i] = number of primes <= i
    prime_count = [0] * (max_n + 1)
    count = 0
    for i in range(2, max_n + 1):
        if is_prime[i]:
            count += 1
        prime_count[i] = count

    maria_wins = 0
    ben_wins = 0

    for i in range(min(x, len(nums))):
        n = nums[i]
        if n < 2:
            ben_wins += 1
        elif prime_count[n] % 2 == 1:
            maria_wins += 1
        else:
            ben_wins += 1

    if maria_wins > ben_wins:
        return "Maria"
    if ben_wins > maria_wins:
        return "Ben"
    return None
