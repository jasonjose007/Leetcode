# Sum of All Odd Length Subarrays
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Math, Prefix Sum

"""
This solution uses a mathematical approach based on combinatorics rather than generating the subarrays. For each element in the array, it calculates how many total odd-length subarrays it will be a part of by determining the number of possible starting and ending positions, and then adds its weighted contribution to the total sum. The time complexity is $O(n)$ because it iterates through the array once, and the space complexity is $O(1)$ as it uses a constant amount of extra memory.
"""

class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        n = len(arr)
        total_sum = 0
        for i in range(n):
            left_elements = i
            right_elements = n - 1 - i
            total_subarrays = (left_elements + 1) * (right_elements + 1)
            odd_subarrays = (total_subarrays + 1) // 2
            total_sum += arr[i] * odd_subarrays
        return total_sum