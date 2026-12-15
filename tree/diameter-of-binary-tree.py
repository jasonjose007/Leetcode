# Diameter of Binary Tree
# Platform: LeetCode
# Difficulty: Easy
# Topics: Tree, Depth-First Search, Binary Tree, DP on Trees

"""
This solution uses a recursive Depth-First Search (DFS) post-order traversal to compute the height of the left and right subtrees for every node. As it calculates the heights, it updates a global `self.diameter` variable by checking if the sum of the left and right subtree heights at the current node exceeds the maximum diameter found so far. The time complexity is $O(N)$ because it visits every node once, and the space complexity is $O(H)$ (where $H$ is the tree height, up to $O(N)$ in the worst case) to store the recursive call stack.
"""

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0
        
        def depth(node):
            if not node:
                return 0
            left_depth = depth(node.left)
            right_depth = depth(node.right)
            self.diameter = max(self.diameter, left_depth + right_depth)
            return max(left_depth, right_depth) + 1
            
        depth(root)
        return self.diameter