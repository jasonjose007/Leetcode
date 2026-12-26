# Binary Trees With Factors
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Hash Table, Dynamic Programming, Sorting

"""
This solution uses dynamic programming combined with sorting and a hash map to count the valid binary trees. It iterates through each element as a potential root and checks all smaller numbers as potential left children; if the remainder divides evenly, the corresponding right child's stored tree count is used to update the root's total ways. The time complexity is $O(N^2)$ due to the nested loops, and the space complexity is $O(N)$ to store the array elements and their respective tree counts in the hash map.
"""

class Solution:
    def numFactoredBinaryTrees(self, arr: list[int]) -> int:
        MOD = 10**9 + 7
        arr.sort()
        n = len(arr)
        dp = {x: 1 for x in arr}
        
        for i in range(n):
            for j in range(i):
                if arr[i] % arr[j] == 0:
                    right = arr[i] // arr[j]
                    if right in dp:
                        dp[arr[i]] = (dp[arr[i]] + dp[arr[j]] * dp[right]) % MOD
                        
        return sum(dp.values()) % MOD