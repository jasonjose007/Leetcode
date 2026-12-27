# Largest Plus Sign
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Dynamic Programming

"""
This solution uses dynamic programming to compute the length of consecutive non-banned cells in all four directions (left, right, up, and down) for every grid position, utilizing a set for $O(1)$ mine lookups. It then iterates through each cell to find the maximum possible plus sign order, which is determined by the minimum of the four directional lengths at that cell. The time complexity is $O(n^2 + m)$ and the space complexity is $O(n^2 + m)$, where $n$ is the grid size and $m$ is the number of mines.
"""

class Solution:
    def orderOfLargestPlusSign(self, n: int, mines: list[list[int]]) -> int:
        banned = set(tuple(m) for m in mines)
        left = [[0] * n for _ in range(n)]
        right = [[0] * n for _ in range(n)]
        up = [[0] * n for _ in range(n)]
        down = [[0] * n for _ in range(n)]
        
        for i in range(n):
            count = 0
            for j in range(n):
                if (i, j) in banned:
                    count = 0
                else:
                    count += 1
                left[i][j] = count
                
            count = 0
            for j in range(n - 1, -1, -1):
                if (i, j) in banned:
                    count = 0
                else:
                    count += 1
                right[i][j] = count
                
        for j in range(n):
            count = 0
            for i in range(n):
                if (i, j) in banned:
                    count = 0
                else:
                    count += 1
                up[i][j] = count
                
            count = 0
            for i in range(n - 1, -1, -1):
                if (i, j) in banned:
                    count = 0
                else:
                    count += 1
                down[i][j] = count
                
        ans = 0
        for i in range(n):
            for j in range(n):
                res = min(left[i][j], right[i][j], up[i][j], down[i][j])
                if res > ans:
                    ans = res
                    
        return ans