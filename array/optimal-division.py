# Optimal Division
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Math, Dynamic Programming

"""
This solution uses a greedy mathematical approach based on the observation that to maximize the value of a division chain $A / B / C / D / \dots$, the numerator should be maximized (by keeping only the first element, $A$, outside the parentheses) and the denominator should be minimized (by grouping all subsequent elements inside parentheses as $/(B / C / D / \dots)$). This allows the algorithm to bypass complex dynamic programming and simply format the string by wrapping elements from the second index onward in parentheses. The time and space complexity are both $O(n)$, where $n$ is the number of elements in `nums`, because it iterates through the list once to convert the elements to strings and construct the final result.
"""

class Solution:
    def optimalDivision(self, nums: List[int]) -> str:
        n = len(nums)
        if n == 1:
            return str(nums[0])
        if n == 2:
            return f"{nums[0]}/{nums[1]}"
        
        ans = f"{nums[0]}/(" + "/".join(str(x) for x in nums[1:]) + ")"
        return ans