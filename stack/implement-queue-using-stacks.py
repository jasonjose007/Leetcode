# Implement Queue using Stacks
# Platform: LeetCode
# Difficulty: Easy
# Topics: Stack, Design, Queue

"""
This solution uses two stacks (`in_stack` and `out_stack`) to simulate FIFO (First-In, First-Out) queue behavior using LIFO (Last-In, First-Out) data structures. New elements are always pushed onto `in_stack`, while `pop` and `peek` operations retrieve elements from `out_stack`, transferring all items from `in_stack` to `out_stack` in reverse order only when `out_stack` becomes empty. This achieves an amortized $O(1)$ time complexity per operation and $O(n)$ space complexity, where $n$ is the total number of elements.
"""

class MyQueue:

    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x: int) -> None:
        self.in_stack.append(x)

    def pop(self) -> int:
        self.peek()
        return self.out_stack.pop()

    def peek(self) -> int:
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
        return self.out_stack[-1]

    def empty(self) -> bool:
        return not self.in_stack and not self.out_stack