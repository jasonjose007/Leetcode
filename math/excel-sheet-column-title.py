# Excel Sheet Column Title
# Platform: LeetCode
# Difficulty: Easy
# Topics: Math, String

"""
The algorithm repeatedly converts the number into a 1-indexed base-26 representation by decrementing `columnNumber` by 1 to align with 0-based modular arithmetic, mapping `columnNumber % 26` to its corresponding character (`'A'` through `'Z'`), and integer-dividing by 26. The characters are gathered from least to most significant digit and reversed at the end to construct the final title string. This approach runs in **$O(\log_{26} n)$ time** and requires **$O(\log_{26} n)$ space** to store the result, where $n$ is `columnNumber`.
"""

class Solution:

    def convertToTitle(self, columnNumber: int) -> str:
        res = []
        while columnNumber > 0:
            columnNumber -= 1
            res.append(chr(ord("A") + columnNumber % 26))
            columnNumber //= 26
        return "".join(reversed(res))