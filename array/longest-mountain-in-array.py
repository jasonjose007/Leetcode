# Longest Mountain in Array
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Two Pointers, Dynamic Programming, Enumeration

"""
This solution identifies peaks (elements strictly greater than both neighbors) and expands outward from each peak to find the left boundary (where the strictly increasing slope begins) and the right boundary (where the strictly decreasing slope ends). It then calculates the mountain's length, updates the maximum found, and efficiently skips the pointer directly to the end of the current mountain. The algorithm achieves an optimal **$O(n)$ time complexity** by visiting each element a constant number of times and uses **$O(1)$ auxiliary space**.
"""

class Solution:
    def longestMountain(self, arr: list[int]) -> int:
        n = len(arr)
        if n < 3:
            return 0
        
        max_len = 0
        i = 1
        
        while i < n - 1:
            if arr[i - 1] < arr[i] > arr[i + 1]:
                left = i - 1
                while left > 0 and arr[left - 1] < arr[left]:
                    left -= 1
                
                right = i + 1
                while right < n - 1 and arr[right] > arr[right + 1]:
                    right += 1
                
                current_len = right - left + 1
                if current_len > max_len:
                    max_len = current_len
                
                i = right
            else:
                i += 1
                
        return max_len