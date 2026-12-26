# Cells with Odd Values in a Matrix
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Math, Simulation

"""
This algorithm tracks the total increment operations for each row and column separately by updating frequency arrays `row_counts` and `col_counts` based on the given indices. It then counts how many rows and columns have an odd number of increments, using the mathematical principle that a cell $(i, j)$ is odd if and only if its row increment count and column increment count have different parities (one odd and one even). The time complexity is $O(m + n + L)$, where $L$ is the number of indices, and the space complexity is $O(m + n)$ to store the row and column counts.
"""

class Solution:
    def oddCells(self, m: int, n: int, indices: list[list[int]]) -> int:
        row_counts = [0] * m
        col_counts = [0] * n
        
        for r, c in indices:
            row_counts[r] += 1
            col_counts[c] += 1
            
        odd_rows = sum(1 for x in row_counts if x % 2 == 1)
        even_rows = m - odd_rows
        
        odd_cols = sum(1 for x in col_counts if x % 2 == 1)
        even_cols = n - odd_cols
        
        return odd_rows * even_cols + even_rows * odd_cols