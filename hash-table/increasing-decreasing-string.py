# Increasing Decreasing String
# Platform: LeetCode
# Difficulty: Easy
# Topics: Hash Table, String, Counting

"""
This solution simulates the "Increasing Decreasing String" problem by using a frequency map (`Counter`) and a sorted list of unique characters to repeatedly build the result string. In each iteration of the `while` loop, it appends characters in ascending order and then in descending order, decrementing their counts until all characters are exhausted. The time complexity is $O(N \cdot K)$, where $N$ is the length of the string and $K$ is the number of unique characters (at most 26), and the space complexity is $O(N + K)$ to store the frequency map and result list.
"""

class Solution:
    def sortString(self, s: str) -> str:
        from collections import Counter
        count = Counter(s)
        unique_chars = sorted(count.keys())
        res = []
        
        while count:
            for c in unique_chars:
                if count[c] > 0:
                    res.append(c)
                    count[c] -= 1
                    if count[c] == 0:
                        del count[c]
            
            for c in reversed(unique_chars):
                if c in count:
                    res.append(c)
                    count[c] -= 1
                    if count[c] == 0:
                        del count[c]
                        
        return "".join(res)