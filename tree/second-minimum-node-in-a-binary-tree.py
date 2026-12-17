# Second Minimum Node In a Binary Tree
# Platform: LeetCode
# Difficulty: Easy
# Topics: Tree, Depth-First Search, Binary Tree

"""
This solution uses a Depth-First Search (DFS) traversal to find the second minimum value, leveraging the property of the tree where each parent node is the minimum of its two children. As it explores the tree, it keeps track of the absolute minimum (`min1`) and updates the second minimum (`min2`) whenever it encounters a value strictly greater than `min1` but smaller than the current `min2`. The time complexity is $O(N)$ since it visits the nodes, and the space complexity is $O(H)$ (where $H$ is the tree height) to store the recursive call stack.
"""

class Solution:
    def findSecondMinimumValue(self, root: TreeNode | None) -> int:
        self.min1 = root.val
        self.min2 = float('inf')
        
        def dfs(node):
            if not node:
                return
            if self.min1 < node.val < self.min2:
                self.min2 = node.val
            elif node.val == self.min1:
                dfs(node.left)
                dfs(node.right)
                
        dfs(root)
        return self.min2 if self.min2 != float('inf') else -1