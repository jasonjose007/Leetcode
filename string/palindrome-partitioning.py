# Palindrome Partitioning
# Platform: LeetCode
# Difficulty: Medium
# Topics: String, Dynamic Programming, Backtracking

"""
This solution uses **dynamic programming** combined with **backtracking (DFS)** to find all possible palindrome partitions of the string. First, it precomputes whether every substring `s[i:j+1]` is a palindrome in a 2D DP table. Then, it uses a backtracking function to build valid partitions, checking the precalculated table in $O(1)$ time to prune non-palindrome branches. The time complexity is $O(N \cdot 2^{N-1})$ due to the exponential nature of generating all partitions, and the space complexity is $O(N^2)$ to store the DP table and recursion stack.
"""

class Solution:
    def partition(self, s: str) -> list[list[str]]:
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = True
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                if s[i] == s[j]:
                    dp[i][j] = True if length == 2 else dp[i + 1][j - 1]

        res = []
        path = []

        def dfs(start):
            if start == n:
                res.append(path.copy())
                return
            for end in range(start, n):
                if dp[start][end]:
                    path.append(s[start:end + 1])
                    dfs(end + 1)
                    path.pop()

        dfs(0)
        return res