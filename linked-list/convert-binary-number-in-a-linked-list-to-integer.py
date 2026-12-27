# Convert Binary Number in a Linked List to Integer
# Platform: LeetCode
# Difficulty: Easy
# Topics: Linked List, Math

"""
This solution uses a bitwise approach to convert the binary linked list to an integer in a single pass. As it traverses the list from the most significant bit to the least, it multiplies the current accumulated answer by 2 (using the left-shift operator `<< 1`) and adds the current node's value using a bitwise OR. This yields a **$O(N)$ time complexity** (where $N$ is the number of nodes) and a **$O(1)$ space complexity** since it only uses a couple of variables for iteration.
"""

class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        ans = 0
        curr = head
        while curr:
            ans = (ans << 1) | curr.val
            curr = curr.next
        return ans