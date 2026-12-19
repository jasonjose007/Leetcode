# Matrix Diagonal Sum
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Matrix

"""
This solution iterates through each row of the matrix once, adding the primary diagonal element `mat[i][i]` and the secondary diagonal element `mat[i][n - 1 - i]` to a running total. To avoid double-counting the center element in matrices with an odd dimension, it conditionally skips the secondary diagonal addition when the indices overlap. The algorithm runs in $O(n)$ time and $O(1)$ auxiliary space, where $n$ is the number of rows in the matrix.
"""

class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        n = len(mat)
        total_sum = 0
        for i in range(n):
            total_sum += mat[i][i]
            if i != n - 1 - i:
                total_sum += mat[i][n - 1 - i]
        return total_sum