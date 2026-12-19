# Convert Integer to the Sum of Two No-Zero Integers
# Platform: LeetCode
# Difficulty: Easy
# Topics: Math

"""
This solution uses a brute-force approach, iterating through possible values of `a` from 1 to `n-1` and calculating the corresponding `b` as `n - a`. A helper function checks if either number contains the digit zero, and the algorithm returns the first pair `[a, b]` where neither number contains a zero. The time complexity is $O(n \log_{10} n)$ because there are up to $n$ iterations and checking for zeros takes logarithmic time with respect to the value of the numbers, while the space complexity is $O(1)$.
"""

class Solution:
    def getNoZeroIntegers(self, n: int) -> list[int]:
        def has_zero(x: int) -> bool:
            while x > 0:
                if x % 10 == 0:
                    return True
                x //= 10
            return False

        for a in range(1, n):
            b = n - a
            if not has_zero(a) and not has_zero(b):
                return [a, b]