# Binary Tree Tilt
# Platform: LeetCode
# Difficulty: Easy
# Topics: Tree, Depth-First Search, Binary Tree, DP on Trees

"""
This solution uses a post-order Depth-First Search (DFS) traversal to recursively compute the sum of values for the left and right subtrees of each node. As it visits each node, it calculates the absolute difference between these subtree sums, adds it to a running `total_tilt`, and returns the total sum of the current subtree up to that point. The algorithm operates in $O(N)$ time complexity and $O(H)$ space complexity, where $N$ is the number of nodes and $H$ is the height of the binary tree.
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findTilt(self, root: Optional[TreeNode]) -> int:
        total_tilt = 0
        
        def dfs(node):
            nonlocal total_tilt
            if not node:
                return 0
            
            left_sum = dfs(node.left)
            right_sum = dfs(node.right)
            
            total_tilt += abs(left_sum - right_sum)
            
            return node.val + left_sum + right_sum
        
        dfs(root)
        return total_tilt