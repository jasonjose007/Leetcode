# Predict the Winner
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Math, Dynamic Programming, Recursion, Minimax, Game Theory, Zero-Sum Game

"""
This solution uses a **top-down dynamic programming (memoized recursion)** approach to simulate the game, where each player tries to maximize their relative score over the subarray `nums[i...j]`. At each step, a player chooses either the left or right number and subtracts the opponent's optimal score from it, returning `True` if the first player's final net score is greater than or equal to zero. The algorithm runs in **$O(N^2)$ time** and **$O(N^2)$ space**, where $N$ is the length of the array, due to the number of unique `(i, j)` states stored in the memoization table.
"""

class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        memo = {}
        
        def dfs(i, j):
            if i > j:
                return 0
            if i == j:
                return nums[i]
            if (i, j) in memo:
                return memo[(i, j)]
            
            take_left = nums[i] - dfs(i + 1, j)
            take_right = nums[j] - dfs(i, j - 1)
            
            memo[(i, j)] = max(take_left, take_right)
            return memo[(i, j)]
        
        return dfs(0, len(nums) - 1) >= 0