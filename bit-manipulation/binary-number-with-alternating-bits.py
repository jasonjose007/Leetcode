# Binary Number with Alternating Bits
# Platform: LeetCode
# Difficulty: Easy
# Topics: Bit Manipulation

"""
This solution uses a clever bitwise trick to check if all adjacent bits are different. First, `n ^= (n >> 1)` creates a number consisting entirely of 1s if the original bits alternated, because XORing a number with its right-shifted self produces 1s wherever adjacent bits differed. Then, `(n & (n + 1)) == 0` verifies that this resulting number is of the form $2^k - 1$ (all 1s), which is a property unique to numbers whose binary representation is a sequence of ones. The time complexity is **$O(1)$** and the space complexity is **$O(1)$** since the bitwise operations execute in constant time regardless of the input size.
"""

class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        n ^= (n >> 1)
        return (n & (n + 1)) == 0