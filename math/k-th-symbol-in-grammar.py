# K-th Symbol in Grammar
# Platform: LeetCode
# Difficulty: Medium
# Topics: Math, Bit Manipulation, Recursion

"""
This solution uses a recursive, divide-and-conquer approach based on the symmetry of the grammar tree, where each row is formed by concatenating the previous row and its binary complement. By finding the midpoint of the current row, it determines whether $k$ falls in the first half (retaining the value from the previous row) or the second half (returning the inverted value). This approach runs in $O(n)$ time and $O(n)$ space due to the recursive call stack of depth $n$.
"""

class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        if n == 1:
            return 0
        mid = 1 << (n - 2)
        if k <= mid:
            return self.kthGrammar(n - 1, k)
        else:
            return 1 - self.kthGrammar(n - 1, k - mid)