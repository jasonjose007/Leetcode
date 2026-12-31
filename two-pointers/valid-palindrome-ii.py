# Valid Palindrome II
# Platform: LeetCode
# Difficulty: Easy
# Topics: Two Pointers, String, Greedy

"""
This solution uses a **two-pointer approach**, starting from both ends of the string and moving inward to check for palindromes. When a mismatched character pair is encountered, it tests the two possible substrings formed by deleting either the left or the right character using a helper function. The algorithm runs in **$O(n)$ time** because the string is traversed at most twice, and uses **$O(1)$ space** since no extra data structures are required.
"""

class Solution:
    def validPalindrome(self, s: str) -> bool:
        def check(i, j):
            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            return True

        i, j = 0, len(s) - 1
        while i < j:
            if s[i] != s[j]:
                return check(i + 1, j) or check(i, j - 1)
            i += 1
            j -= 1
        return True