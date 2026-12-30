# Kth Distinct String in an Array
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Hash Table, String, Counting

"""
This solution uses a hash map (`Counter`) to first count the frequency of each string in the input array. It then iterates through the original array a second time to find elements with a frequency of exactly one, keeping track of how many distinct strings have been encountered. The time complexity is $O(N)$ and the space complexity is $O(N)$ to store the frequencies of the $N$ strings.
"""

from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counts = Counter(arr)
        distinct_count = 0
        for s in arr:
            if counts[s] == 1:
                distinct_count += 1
                if distinct_count == k:
                    return s
        return ""