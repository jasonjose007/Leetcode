# Two Sum IV - Input is a BST
# Platform: LeetCode
# Difficulty: Easy
# Topics: Hash Table, Two Pointers, Tree, Depth-First Search, Breadth-First Search, Binary Search Tree, Binary Tree

"""
This solution uses a Depth-First Search (DFS) traversal combined with a hash set to find if two nodes sum up to $k$. As it visits each node, it checks if the complement ($k - \text{node.val}$) is already in the set; if not, it adds the current node's value to the set and recursively checks its children. The time complexity is $O(N)$ and the space complexity is $O(N)$, where $N$ is the number of nodes in the BST, to store the set and the recursion stack.
"""

class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        seen = set()
        def dfs(node):
            if not node:
                return False
            if k - node.val in seen:
                return True
            seen.add(node.val)
            return dfs(node.left) or dfs(node.right)
        
        return dfs(root)