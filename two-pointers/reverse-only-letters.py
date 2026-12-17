# Reverse Only Letters
# Platform: LeetCode
# Difficulty: Easy
# Topics: Two Pointers, String

"""
This solution uses a two-pass approach where it first extracts all alphabetic characters from the string into a list to be used as a LIFO stack. It then iterates through the original string, replacing each letter with the popped end of the letter list while leaving non-letter characters in their original positions. This algorithm operates in $O(N)$ time complexity and $O(N)$ space complexity, where $N$ is the length of the string.
"""

class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        letters = [c for c in s if c.isalpha()]
        ans = []
        for c in s:
            if c.isalpha():
                ans.append(letters.pop())
            else:
                ans.append(c)
        return "".join(ans)