# Range Sum of BST
# Platform: LeetCode
# Difficulty: Easy
# Topics: Tree, Depth-First Search, Binary Search Tree, Binary Tree

"""
This solution uses a depth-first search (DFS) that leverages the properties of a Binary Search Tree (BST) to prune unnecessary branches. If a node's value is less than the `low` bound, it ignores the left subtree and only searches the right; conversely, if the value exceeds the `high` bound, it only searches the left subtree. The time complexity is $O(N)$ in the worst case (where $N$ is the number of nodes), and the space complexity is $O(H)$ (where $H$ is the height of the tree) due to the recursive call stack.
"""

class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        if not root:
            return 0
        if root.val < low:
            return self.rangeSumBST(root.right, low, high)
        if root.val > high:
            return self.rangeSumBST(root.left, low, high)
        return root.val + self.rangeSumBST(root.left, low, high) + self.rangeSumBST(root.right, low, high)