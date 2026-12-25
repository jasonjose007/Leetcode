# Bulb Switcher II
# Platform: LeetCode
# Difficulty: Medium
# Topics: Math, Bit Manipulation, Depth-First Search, Breadth-First Search

"""
This solution uses a case-analysis approach based on mathematical reduction, since the state space of $n$ bulbs after a given number of presses collapses to a very small number of unique configurations due to the periodic nature of the four operations. By checking the boundary conditions for the number of bulbs ($n$) and the number of button presses, it directly returns the pre-computed maximum number of possible states. This yields an optimal **$O(1)$ time complexity** and **$O(1)$ space complexity**.
"""

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1
        if n == 1:
            return 2 if presses >= 1 else 1
        if n == 2:
            if presses == 1:
                return 3
            if presses == 2:
                return 4
            return 4
        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8
