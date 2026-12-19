# Binary Tree Right Side View
# Platform: LeetCode
# Difficulty: Medium
# Topics: Tree, Depth-First Search, Breadth-First Search, Binary Tree

"""
This solution uses a Breadth-First Search (BFS) level-order traversal to visit the binary tree level by level. By appending the last node of each level (`queue[-1]`) to the result list, it captures the rightmost visible node from each depth. The time complexity is $O(N)$ and the space complexity is $O(N)$ to store the nodes, where $N$ is the number of nodes in the tree.
"""

class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
        
        res = []
        queue = [root]
        
        while queue:
            res.append(queue[-1].val)
            next_queue = []
            for node in queue:
                if node.left:
                    next_queue.append(node.left)
                if node.right:
                    next_queue.append(node.right)
            queue = next_queue
            
        return res