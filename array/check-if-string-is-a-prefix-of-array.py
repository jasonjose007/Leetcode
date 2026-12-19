# Check If String Is a Prefix of Array
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Two Pointers, String

"""
This algorithm iterates through the list of words, cumulatively concatenating each word to a running string and checking if it matches the target string `s`. If the accumulated string ever exceeds the length of `s`, it immediately returns `false` to optimize performance. The time complexity is $O(N)$ where $N$ is the total length of all characters in `words` (up to the point where `s` is matched or exceeded), and the space complexity is $O(N)$ to store the growing concatenated string.
"""

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        current = ""
        for word in words:
            current += word
            if current == s:
                return True
            if len(current) > len(s):
                return False
        return False