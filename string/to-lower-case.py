# To Lower Case
# Platform: LeetCode
# Difficulty: Easy
# Topics: String

"""
This solution leverages Python's built-in `lower()` method, which is implemented in highly optimized C to iterate through the string and convert any uppercase ASCII characters to their lowercase equivalents by adjusting their ASCII values. The time complexity is $O(n)$ and the space complexity is $O(n)$, where $n$ is the length of the string, because it must examine every character and allocate a new string in memory for the result.
"""

class Solution:
    def toLowerCase(self, s: str) -> str:
        return s.lower()