# Maximum Distance in Arrays
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Greedy

"""
This solution uses a greedy approach, iterating through the arrays while maintaining the running minimum and maximum values seen so far (excluding the current array). At each step, it calculates potential maximum distances by comparing the current array's endpoints with the previously tracked extremes, updating the global maximum distance (`ans`) accordingly. The algorithm runs in **$O(n)$ time** (where $n$ is the number of arrays) by visiting each array once and uses **$O(1)$ space** as it only stores a few variables for tracking extremes.
"""

class Solution:
    def maxDistance(self, arrays: list[list[int]]) -> int:
        ans = 0
        min_val = arrays[0][0]
        max_val = arrays[0][-1]
        
        for i in range(1, len(arrays)):
            arr = arrays[i]
            ans = max(ans, abs(arr[-1] - min_val), abs(max_val - arr[0]))
            min_val = min(min_val, arr[0])
            max_val = max(max_val, arr[-1])
            
        return ans