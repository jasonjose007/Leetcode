# First Matching Character From Both Ends
# Platform: LeetCode
# Difficulty: Easy
# Topics: Two Pointers, String

"""
The algorithm performs a linear scan through the string `s` from left to right, comparing each character at index `i` with its mirrored counterpart from the end at index `n - i - 1`. It immediately returns the first index `i` where these characters match, or `-1` if no matching pair is found after checking the entire string. This approach runs in $O(n)$ time, where $n$ is the length of the string, and uses $O(1)$ auxiliary space since it only stores a few integer variables.
"""

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1