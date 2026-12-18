# Maximize Sum Of Array After K Negations
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Greedy, Sorting

"""
This algorithm first sorts the array to greedily negate as many negative numbers as possible starting from the smallest (most negative), which maximizes the overall sum using up to $k$ operations. If any negation operations remain ($k > 0$) and $k$ is odd, it sorts the array a second time and negates the smallest absolute value element. The time complexity is $O(N \log N)$ due to the sorting steps, and the space complexity is $O(1)$ auxiliary space (ignoring the space used by the sorting algorithm).
"""

class Solution:
    def largestSumAfterKNegations(self, nums: list[int], k: int) -> int:
        nums.sort()
        for i in range(len(nums)):
            if nums[i] < 0 and k > 0:
                nums[i] = -nums[i]
                k -= 1
        
        if k > 0 and k % 2 == 1:
            nums.sort()
            nums[0] = -nums[0]
            
        return sum(nums)