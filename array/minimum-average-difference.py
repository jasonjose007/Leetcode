# Minimum Average Difference
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Prefix Sum

"""
This algorithm uses a prefix sum approach by first calculating the total sum of `nums` and then iterating through each index while maintaining a running `left_sum`. At every index, it derives the `right_sum` by subtracting `left_sum` from `total_sum`, computes the floored averages of both subarrays (treating the empty right subarray at the last index as 0), and tracks the index that yields the smallest absolute difference. The solution runs in $O(n)$ time due to the linear
 pass over the array and uses $O(1)$ auxiliary space since it only maintains a few scalar variables.
"""

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0
        
        min_diff = float('inf')
        min_idx = -1
        
        for i in range(n):
            left_sum += nums[i]
            right_sum = total_sum - left_sum
            
            left_avg = left_sum // (i + 1)
            right_avg = right_sum // (n - i - 1) if i < n - 1 else 0
            
            diff = abs(left_avg - right_avg)
            
            if diff < min_diff:
                min_diff = diff
                min_idx = i
                
        return min_idx