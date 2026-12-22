# Minimum Deletions for At Most K Distinct Characters
# Platform: LeetCode
# Difficulty: Easy
# Topics: Hash Table, String, Greedy, Sorting, Counting

"""
This solution counts the frequency of each character in the string and sorts these frequencies in descending order. If the number of distinct characters exceeds $k$, it greedily deletes all occurrences of the least frequent characters by summing the frequencies from index $k$ onward. The time complexity is $O(N + U \log U)$ where $N$ is the string length and $U$ is the number of unique characters, and the space complexity is $O(U)$ to store the character counts.
"""

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        from collections import Counter
        counts = Counter(s)
        freqs = sorted(counts.values(), reverse=True)
        
        if len(freqs) <= k:
            return 0
        
        return sum(freqs[k:])