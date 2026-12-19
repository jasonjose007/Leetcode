# 1-bit and 2-bit Characters
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array

"""
This solution uses a greedy iteration approach, starting from the beginning of the array and advancing the index by 2 steps if it encounters a `1` (indicating a 2-bit character) or by 1 step if it encounters a `0` (indicating a 1-bit character). By stopping just before the last element, the algorithm checks whether the final character successfully lands on the last bit (`i == n - 1`). The time complexity is $O(n)$ because it traverses the array at most once, and the space complexity is $O(1)$ since it only uses a constant amount of extra memory.
"""

class Solution:
    def isOneBitCharacter(self, bits: list[int]) -> bool:
        i = 0
        n = len(bits)
        while i < n - 1:
            if bits[i] == 1:
                i += 2
            else:
                i += 1
        return i == n - 1