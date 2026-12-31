# Kth Largest Element in a Stream
# Platform: LeetCode
# Difficulty: Easy
# Topics: Tree, Design, Binary Search Tree, Heap (Priority Queue), Binary Tree, Data Stream

"""
This solution uses a min-heap of size $k$ to track the $k$ largest elements, ensuring the smallest among them (the $k$-th largest overall) always sits at the root. When a new value is added, it is pushed to the heap only if it is larger than the current root (or if the heap isn't full yet), maintaining the fixed size by popping the smallest element. The time complexity is $O(N \log N + M \log k)$ where $N$ is the initial number of elements and $M$ is the number of `add` operations, while the space complexity is $O(k)$ to store the heap.
"""

import heapq

class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.min_heap = nums
        heapq.heapify(self.min_heap)
        while len(self.min_heap) > k:
            heapq.heappop(self.min_heap)

    def add(self, val: int) -> int:
        if len(self.min_heap) < self.k:
            heapq.heappush(self.min_heap, val)
        elif val > self.min_heap[0]:
            heapq.heappushpop(self.min_heap, val)
        return self.min_heap[0]