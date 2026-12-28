# Linked List Components
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Hash Table, Linked List

"""
This solution converts the `nums` list into a hash set for $O(1)$ lookups and traverses the linked list node by node. It increments the component count whenever it transitions from a node not in the set to one that is, effectively counting the number of contiguous segments of connected nodes that exist within `nums`. The time complexity is $O(N + M)$ and the space complexity is $O(M)$, where $N$ is the length of the linked list and $M$ is the size of `nums`.
"""

class Solution:
    def numComponents(self, head: ListNode | None, nums: list[int]) -> int:
        num_set = set(nums)
        components = 0
        in_component = False
        
        curr = head
        while curr:
            if curr.val in num_set:
                if not in_component:
                    components += 1
                    in_component = True
            else:
                in_component = False
            curr = curr.next
            
        return components