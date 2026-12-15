# Sum of Two Integers
# Platform: LeetCode
# Difficulty: Medium
# Topics: Math, Bit Manipulation

"""
This solution uses **bitwise manipulation** (specifically full-adder logic with XOR for addition and AND with bit-shifting for the carry) to add two integers without using the `+` or `-` operators. Because Python integers have infinite precision, the bitwise masks (`MASK` and `MAX_INT`) are used to simulate standard 32-bit integer overflow and handle negative numbers correctly. The **time complexity is $O(1)$** (or $O(1)$ operations, bounded by the fixed 32-bit integer size) and the **space complexity is $O(1)$** as it only uses a few variables for manipulation.
"""

class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF
        MAX_INT = 0x7FFFFFFF
        
        while b != 0:
            carry = (a & b) & MASK
            a = (a ^ b) & MASK
            b = (carry << 1) & MASK
            
        return a if a <= MAX_INT else ~(a ^ MASK)