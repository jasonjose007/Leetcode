# Find Center of Star Graph
# Platform: LeetCode
# Difficulty: Easy
# Topics: Graph Theory

"""
This algorithm finds the center of a star graph by exploiting the property that the center node must be connected to every other node, meaning it will appear in every edge. Therefore, it only needs to compare the first two edges; if the first node of the `first_edge` is present in the `second_edge`, it is the center, otherwise it is the second node. This solution operates in **$O(1)$** time and **$O(1)$** space because it only accesses a constant number of elements regardless of the graph's size.
"""

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        first_edge = edges[0]
        second_edge = edges[1]
        
        if first_edge[0] in second_edge:
            return first_edge[0]
        return first_edge[1]