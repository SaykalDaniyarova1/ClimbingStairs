"""
Climbing Stairs Problem - All Solutions
========================================
Problem: You are climbing a staircase with n steps.
Each time you can climb either 1 or 2 steps.
Find the number of distinct ways to reach the top.
"""


def climbStairs_recursive(n):
    """
    Solution 1: Naive Recursive Approach
    Time Complexity: O(2^n)
    Space Complexity: O(n)
    """
    if n == 1:
        return 1
    if n == 2:
        return 2

    return climbStairs_recursive(n - 1) + climbStairs_recursive(n - 2)


def climbStairs_memoization(n, memo=None):
    """
    Solution 2: Memoization (Top-Down DP)
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]

    if n == 1:
        return 1
    if n == 2:
        return 2

    memo[n] = climbStairs_memoization(n - 1, memo) + climbStairs_memoization(
        n - 2, memo
    )
    return memo[n]


def climbStairs_tabulation(n):
    """
    Solution 3: Tabulation (Bottom-Up DP)
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if n <= 2:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 2

    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


def climbStairs_optimized(n):
    """
    Solution 4: Space-Optimized Solution
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n <= 2:
        return n

    prev2 = 1  # f(1)
    prev1 = 2  # f(2)

    for i in range(3, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current

    return prev1


# Testing all solutions
if __name__ == "__main__":
    test_cases = [1, 2, 3, 5, 10]

    print("=" * 70)
    print("CLIMBING STAIRS - ALL SOLUTIONS")
    print("=" * 70)

    for n in test_cases:
        print(f"\n{'─' * 70}")
        print(f"Test case: n = {n}")
        print(f"{'─' * 70}")

        # Solution 1: Recursive (only for small n to avoid timeout)
        if n <= 10:
            result1 = climbStairs_recursive(n)
            print(f"Solution 1 (Recursive):       {result1}")
        else:
            print(f"Solution 1 (Recursive):       Skipped (too slow for n={n})")

        # Solution 2: Memoization
        result2 = climbStairs_memoization(n)
        print(f"Solution 2 (Memoization):     {result2}")

        # Solution 3: Tabulation
        result3 = climbStairs_tabulation(n)
        print(f"Solution 3 (Tabulation):      {result3}")

        # Solution 4: Optimized
        result4 = climbStairs_optimized(n)
        print(f"Solution 4 (Optimized):       {result4}")

    print(f"\n{'=' * 70}")
    print("COMPLEXITY COMPARISON")
    print(f"{'=' * 70}")
    print(f"{'Solution':<30} {'Time':<15} {'Space':<15}")
    print(f"{'-' * 70}")
    print(f"{'1. Recursive':<30} {'O(2^n)':<15} {'O(n)':<15}")
    print(f"{'2. Memoization':<30} {'O(n)':<15} {'O(n)':<15}")
    print(f"{'3. Tabulation':<30} {'O(n)':<15} {'O(n)':<15}")
    print(f"{'4. Space-Optimized':<30} {'O(n)':<15} {'O(1)':<15} ✓ Best")
    print(f"{'=' * 70}\n")
