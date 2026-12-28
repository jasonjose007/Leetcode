# Clone Graph
# Platform: LeetCode
# Difficulty: Medium
# Topics: Hash Table, Depth-First Search, Breadth-First Search, Graph Theory

"""
This solution uses a Depth-First Search (DFS) traversal combined with a hash map (`visited`) to recursively clone the graph. The hash map tracks original nodes as keys and their corresponding cloned nodes as values, which prevents infinite loops in cyclic graphs and ensures each node is only copied once. Both the time complexity and space complexity are $O(N + M)$, where $N$ is the number of nodes and $M$ is the number of edges, as every node and neighbor must be visited and stored.
"""

from typing import Optional

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        visited = {}
        
        def dfs(curr):
            if curr in visited:
                return visited[curr]
            
            copy = Node(curr.val)
            visited[curr] = copy
            
            for neighbor in curr.neighbors:
                copy.neighbors.append(dfs(neighbor))
                
            return copy
        
        return dfs(node)
