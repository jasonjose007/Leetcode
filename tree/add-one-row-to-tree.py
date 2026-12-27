# Add One Row to Tree
# Platform: LeetCode
# Difficulty: Medium
# Topics: Tree, Depth-First Search, Breadth-First Search, Binary Tree

"""
This solution uses a Depth-First Search (DFS) approach to traverse the binary tree until it reaches the level just above the target depth (`depth - 1`). At that level, it creates two new nodes with the given value, inserts them as the left and right children of the current node, and re-attaches the original subtrees to the new nodes' corresponding outer children. The time complexity is $O(N)$ and the space complexity is $O(H)$ (where $N$ is the number of nodes and $H$ is the height of the tree) to account for the recursive call stack.
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def addOneRow(self, root: Optional[TreeNode], val: int, depth: int) -> Optional[TreeNode]:
        if depth == 1:
            new_root = TreeNode(val)
            new_root.left = root
            return new_root
        
        def dfs(node, current_depth):
            if not node:
                return
            if current_depth == depth - 1:
                left_child = TreeNode(val)
                right_child = TreeNode(val)
                
                left_child.left = node.left
                right_child.right = node.right
                
                node.left = left_child
                node.right = right_child
            else:
                dfs(node.left, current_depth + 1)
                dfs(node.right, current_depth + 1)

        dfs(root, 1)
        return root