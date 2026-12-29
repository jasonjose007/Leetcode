# Maximum Profit from Valid Topological Order in DAG
# Platform: LeetCode
# Difficulty: Hard
# Topics: Array, Dynamic Programming, Bit Manipulation, Graph Theory, Topological Sort, Bitmask

"""
This solution uses **Memoized Dynamic Programming with Bitmasking** to find the optimal topological ordering. It iterates through all possible subsets of included nodes (represented as bits), and at each step, it greedily tries to add any unvisited node whose prerequisites are fully satisfied (checked via `parent_mask`). 

The time complexity is **$O(n \cdot 2^n)$** because there are $2^n$ possible states, and for each state, it loops through $n$ nodes. The space complexity is also **$O(2^n)$** to store the memoization table of size $2^n$.
"""

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        parent_mask = [0] * n
        for u, v in edges:
            parent_mask[v] |= (1 << u)
            
        memo = {}
        
        def dp(mask):
            if mask == (1 << n) - 1:
                return 0
            if mask in memo:
                return memo[mask]
            
            pos = bin(mask).count('1') + 1
            max_p = 0
            
            for i in range(n):
                if not (mask & (1 << i)):
                    if (mask & parent_mask[i]) == parent_mask[i]:
                        res = score[i] * pos + dp(mask | (1 << i))
                        if res > max_p:
                            max_p = res
                            
            memo[mask] = max_p
            return max_p

        return dp(0)
