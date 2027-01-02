# Remove Duplicates from Sorted List II
# Platform: LeetCode
# Difficulty: Medium
# Topics: Linked List, Two Pointers

"""
This solution uses a dummy node and a two-pointer approach (`prev` and `curr`) to traverse the sorted linked list and skip all nodes that have duplicate values. When a duplicate sequence is detected, the inner loop advances `curr` to the last occurrence, allowing `prev.next` to bypass the entire duplicate group; otherwise, `prev` moves forward normally. The algorithm runs in $O(N)$ time and uses $O(1)$ extra space, where $N$ is the number of nodes in the list.
"""

class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0, head)
        prev = dummy
        
        curr = head
        while curr:
            if curr.next and curr.val == curr.next.val:
                while curr.next and curr.val == curr.next.val:
                    curr = curr.next
                prev.next = curr.next
            else:
                prev = prev.next
            curr = curr.next
            
        return dummy.next