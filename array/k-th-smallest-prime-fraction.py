# K-th Smallest Prime Fraction
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Two Pointers, Binary Search, Sorting, Heap (Priority Queue)

"""
This solution uses **binary search** on the possible range of fraction values `[0.0, 1.0]` to find the $k$-th smallest prime fraction. For each midpoint, it uses a two-pointer approach to count how many fractions are less than or equal to `mid` while simultaneously tracking the maximum fraction among those counted. The time complexity is $O(N \log(\text{tolerance}))$ where $N$ is the length of the array and the space complexity is $O(1)$ since it only uses a constant amount of extra memory.
"""

class Solution:
    def kthSmallestPrimeFraction(self, arr: list[int], k: int) -> list[int]:
        n = len(arr)
        left, right = 0.0, 1.0
        
        while left < right:
            mid = (left + right) / 2
            count = 0
            p, q = 0, 1
            j = 1
            
            for i in range(n):
                while j < n and arr[i] > mid * arr[j]:
                    j += 1
                count += n - j
                if j < n and arr[i] * q > p * arr[j]:
                    p, q = arr[i], arr[j]
            
            if count == k:
                return [p, q]
            elif count < k:
                left = mid
            else:
                right = mid
        
        return []