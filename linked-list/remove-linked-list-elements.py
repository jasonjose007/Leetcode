# Remove Linked List Elements
# Platform: LeetCode
# Difficulty: Easy
# Topics: Linked List, Recursion

"""
This solution uses a dummy head node to handle edge cases—like removing the actual head—uniformly, iterating through the list with a pointer (`curr`) to check the next node's value. If `curr.next` matches the target value, it bypasses that node by updating the pointer, and otherwise advances to the next node. The algorithm runs in $O(n)$ time complexity by visiting each of the $n$ nodes once and uses $O(1)$ auxiliary space complexity since it only requires a few pointers.
"""

class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        dummy = ListNode(0, head)
        curr = dummy
        while curr.next:
            if curr.next.val == val:
                curr.next = curr.next.next
            else:
                curr = curr.next
        return dummy.next