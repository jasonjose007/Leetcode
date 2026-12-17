# Thousand Separator
# Platform: LeetCode
# Difficulty: Easy
# Topics: String

"""
This solution converts the integer into a string and iterates through its characters in reverse, appending a dot (`.`) every three characters to mark the thousands separators. Finally, it reverses the collected characters and joins them back into the formatted string. Both the time and space complexity are $O(d)$, where $d$ is the number of digits in the integer $n$.
"""

class Solution:
    def thousandSeparator(self, n: int) -> str:
        s = str(n)
        res = []
        for i, c in enumerate(reversed(s)):
            if i > 0 and i % 3 == 0:
                res.append('.')
            res.append(c)
        return "".join(reversed(res))