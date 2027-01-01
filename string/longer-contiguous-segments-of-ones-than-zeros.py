# Longer Contiguous Segments of Ones than Zeros
# Platform: LeetCode
# Difficulty: Easy
# Topics: String

"""
This algorithm iterates through the string once, using running counters to track the length of the current contiguous segment of '1's or '0's while resetting the opposite counter whenever the character changes. It continuously updates the maximum lengths found so far and finally returns whether the maximum length of '1's strictly exceeds that of '0's. The time complexity is $O(n)$ where $n$ is the length of the string, and the space complexity is $O(1)$ since it only uses a few variables for tracking counts and maximums.
"""

class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        max_ones = 0
        max_zeros = 0
        curr_ones = 0
        curr_zeros = 0
        
        for char in s:
            if char == '1':
                curr_ones += 1
                curr_zeros = 0
                if curr_ones > max_ones:
                    max_ones = curr_ones
            else:
                curr_zeros += 1
                curr_ones = 0
                if curr_zeros > max_zeros:
                    max_zeros = curr_zeros
                    
        return max_ones > max_zeros