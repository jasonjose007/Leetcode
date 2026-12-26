# Shuffle String
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, String

"""
This algorithm reconstructs the shuffled string by initializing an empty list of the same length and iterating through the characters of `s` alongside their target positions given by `indices`. It places each character directly into its correct index in the list, and finally joins the list back into a single string. Both the time and space complexities are $O(n)$, where $n$ is the length of the string, as it processes each character once and uses a temporary list proportional to the input size.
"""

class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        res = [''] * len(s)
        for char, idx in zip(s, indices):
            res[idx] = char
        return ''.join(res)