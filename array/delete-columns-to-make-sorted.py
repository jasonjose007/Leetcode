# Delete Columns to Make Sorted
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, String, Longest Increasing Subsequence

"""
This solution uses a column-by-column greedy approach to check if each vertical column of strings is sorted in non-decreasing order from top to bottom. If any adjacent characters in a column are out of order, that column is marked for deletion, and the algorithm immediately moves on to check the next column. The time complexity is $O(N \times M)$ and the space complexity is $O(1)$, where $N$ is the number of strings and $M$ is the length of each string.
"""

class Solution:
    def minDeletionSize(self, strs: list[str]) -> int:
        rows = len(strs)
        cols = len(strs[0])
        deleted = 0
        
        for c in range(cols):
            for r in range(rows - 1):
                if strs[r][c] > strs[r + 1][c]:
                    deleted += 1
                    break
                    
        return deleted