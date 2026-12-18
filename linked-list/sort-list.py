# Sort List
# Platform: LeetCode
# Difficulty: Medium
# Topics: Linked List, Two Pointers, Divide and Conquer, Sorting, Merge Sort

"""
This solution uses the **Merge Sort** algorithm tailored for linked lists, employing a divide-and-conquer approach. It finds the middle of the list using slow and fast pointers, recursively splits the list into halves until individual nodes are reached, and then merges the sorted halves back together in ascending order. The time complexity is **$O(n \log n)$** due to the recursive division and linear-time merging, and the space complexity is **$O(\log n)$** to account for the call stack during recursion.
"""

class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            
        mid = slow.next
        slow.next = None
        
        left = self.sortList(head)
        right = self.sortList(mid)
        
        dummy = ListNode(0)
        curr = dummy
        
        while left and right:
            if left.val < right.val:
                curr.next = left
                left = left.next
            else:
                curr.next = right
                right = right.next
            curr = curr.next
            
        curr.next = left if left else right
        return dummy.next