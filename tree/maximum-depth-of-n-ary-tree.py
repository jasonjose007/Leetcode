# Maximum Depth of N-ary Tree
# Platform: LeetCode
# Difficulty: Easy
# Topics: Tree, Depth-First Search, Breadth-First Search

"""
This solution uses a **recursive Depth-First Search (DFS)** algorithm to traverse the N-ary tree. It checks if the current node is null or a leaf, and otherwise computes the maximum depth by recursively finding the maximum depth among all its children and adding one. The **time complexity is $O(N)$** and the **space complexity is $O(H)$**, where $N$ is the number of nodes and $H$ is the height of the tree (due to the recursive call stack).
"""

class Solution:
    def maxDepth(self, root: 'Node') -> int:
        if not root:
            return 0
        if not root.children:
            return 1
        return 1 + max(self.maxDepth(child) for child in root.children)