# Hamming Distance
# Platform: LeetCode
# Difficulty: Easy
# Topics: Bit Manipulation

"""
This solution uses the bitwise XOR operator (`^`) to find the positions where the binary representations of integers `x` and `y` differ, resulting in a number whose set bits correspond to the Hamming distance. It then converts this result into a binary string using `bin()` and counts the number of `1`s using the `count()` method. The time and space complexities are both $O(\log(\max(x, y)))$, or $O(1)$ effectively for 32-bit integers, because the number of bits processed is proportional to the logarithm of the input values.
"""

class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        return bin(x ^ y).count('1')