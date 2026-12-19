# Array Nesting
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Depth-First Search

"""
This solution uses a greedy cycle-detection approach to find the length of the longest permutation cycle in the array. By iterating through each element and following its directed indices until a visited node is encountered, it measures the size of that specific nested set while marking all its elements as visited to avoid redundant work. The time complexity is $O(n)$ because each element is visited at most twice, and the space complexity is $O(n)$ to store the `visited` boolean array.
"""

class Solution:
    def arrayNesting(self, nums: list[int]) -> int:
        n = len(nums)
        visited = [False] * n
        max_len = 0
        
        for i in range(n):
            if not visited[i]:
                curr = i
                length = 0
                while not visited[curr]:
                    visited[curr] = True
                    curr = nums[curr]
                    length += 1
                if length > max_len:
                    max_len = length
                    
        return max_len