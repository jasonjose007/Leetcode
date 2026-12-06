# Maximum Gap
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Sorting, Bucket Sort, Radix Sort, Pigeonhole Principle

"""
This solution uses a **Bucket Sort** approach leveraging the Pigeonhole Principle to find the maximum gap without sorting the entire array. By partitioning the range of numbers into equal-sized buckets, it guarantees that the maximum gap occurs between the maximum element of one bucket and the minimum element of the next non-empty bucket, allowing the algorithm to only track each bucket's minimum and maximum values. This achieves a linear **$O(N)$ time complexity** and **$O(N)$ space complexity**, where $N$ is the number of elements in the array.
"""

class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        n = len(nums)
        if n < 2:
            return 0

        min_val, max_val = min(nums), max(nums)
        if min_val == max_val:
            return 0

        gap = max(1, (max_val - min_val) // (n - 1))
        bucket_count = (max_val - min_val) // gap + 1

        buckets_min = [float('inf')] * bucket_count
        buckets_max = [float('-inf')] * bucket_count

        for x in nums:
            idx = (x - min_val) // gap
            if x < buckets_min[idx]:
                buckets_min[idx] = x
            if x > buckets_max[idx]:
                buckets_max[idx] = x

        max_gap = 0
        prev_max = min_val

        for i in range(bucket_count):
            if buckets_min[i] == float('inf'):
                continue
            max_gap = max(max_gap, buckets_min[i] - prev_max)
            prev_max = buckets_max[i]

        return max_gap