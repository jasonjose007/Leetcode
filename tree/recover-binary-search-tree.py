# Recover Binary Search Tree
# Platform: LeetCode
# Difficulty: Medium
# Topics: Tree, Depth-First Search, Binary Search Tree, Binary Tree

"""
This solution uses **Morris In-Order Traversal** to find the two swapped nodes in $O(1)$ auxiliary space by temporarily modifying tree pointers to create a threaded binary tree. As it traverses the tree in ascending order, it compares each node with its predecessor (`prev`) to identify the two out-of-order nodes (`first` and `second`), whose values are then swapped at the end. The time complexity is $O(N)$ because every node is visited a constant number of times, and the space complexity is $O(1)$ since no recursion stack or explicit queue is used.
"""

class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        first = second = prev = None
        
        current = root
        while current:
            if current.left:
                pre = current.left
                while pre.right and pre.right != current:
                    pre = pre.right
                
                if not pre.right:
                    pre.right = current
                    current = current.left
                else:
                    pre.right = None
                    if prev and prev.val > current.val:
                        if not first:
                            first = prev
                        second = current
                    prev = current
                    current = current.right
            else:
                if prev and prev.val > current.val:
                    if not first:
                        first = prev
                    second = current
                prev = current
                current = current.right
                
        if first and second:
            first.val, second.val = second.val, first.val