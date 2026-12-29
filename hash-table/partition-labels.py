# Partition Labels
# Platform: LeetCode
# Difficulty: Medium
# Topics: Hash Table, Two Pointers, String, Greedy

"""
This algorithm first records the last index of every character in the string using a hash map. It then iterates through the string while maintaining a running `end` boundary that extends as far as the last occurrence of any character seen so far. Whenever the current index `i` reaches this `end` boundary, it completes a valid partition, records its length, and starts a new partition. The time complexity is $O(N)$ and the space complexity is $O(1)$ (or $O(V)$ where $V$ is the fixed alphabet size of 26).
"""

class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        last_occurrence = {char: i for i, char in enumerate(s)}
        
        result = []
        start = 0
        end = 0
        
        for i, char in enumerate(s):
            end = max(end, last_occurrence[char])
            if i == end:
                result.append(end - start + 1)
                start = i + 1
                
        return result