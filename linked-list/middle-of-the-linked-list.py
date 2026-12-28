# Middle of the Linked List
# Platform: LeetCode
# Difficulty: Easy
# Topics: Linked List, Two Pointers

"""
This solution uses the "slow and fast pointer" (or tortoise and hare) algorithm, where the `slow` pointer advances one step at a time while the `fast` pointer advances two steps. When the `fast` pointer reaches the end of the list, the `slow` pointer is positioned exactly at the middle node. This approach achieves an optimal time complexity of $O(N)$ and a space complexity of $O(1)$, where $N$ is the number of nodes in the linked list.
"""

class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow