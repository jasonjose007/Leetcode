# Best Time to Buy and Sell Stock with Transaction Fee
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Dynamic Programming, Greedy

"""
This solution uses a greedy dynamic programming approach to track two states as it iterates through the prices: `cash` (the maximum profit without a stock) and `hold` (the maximum profit holding a stock). On each day, it updates these states by deciding whether to maintain the previous state or to sell/buy a stock, accounting for the transaction fee upon selling. The algorithm runs in $O(n)$ time complexity and uses $O(1)$ space complexity, where $n$ is the number of days.
"""

class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        cash = 0
        hold = -prices[0]
        
        for i in range(1, len(prices)):
            cash = max(cash, hold + prices[i] - fee)
            hold = max(hold, cash - prices[i])
            
        return cash