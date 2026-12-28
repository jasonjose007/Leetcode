# Push Dominoes
# Platform: LeetCode
# Difficulty: Medium
# Topics: Two Pointers, String, Dynamic Programming

"""
This solution uses a **two-pass force-propagation algorithm** to simulate the effect of falling dominoes by calculating the net force acting on each position. The first pass iterates from left to right to compute the falling force of 'R' dominoes, while the second pass iterates from right to left to subtract the opposing force of 'L' dominoes. Finally, a linear scan compares the net forces to construct the resulting string, achieving an optimal **$O(n)$ time complexity** and **$O(n)$ space complexity**.
"""

class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        dom = list(dominoes)
        n = len(dom)
        forces = [0] * n
        
        f = 0
        for i in range(n):
            if dom[i] == 'R':
                f = n
            elif dom[i] == 'L':
                f = 0
            else:
                f = max(f - 1, 0)
            forces[i] += f
            
        f = 0
        for i in range(n - 1, -1, -1):
            if dom[i] == 'L':
                f = n
            elif dom[i] == 'R':
                f = 0
            else:
                f = max(f - 1, 0)
            forces[i] -= f
            
        res = []
        for i in range(n):
            if forces[i] > 0:
                res.append('R')
            elif forces[i] < 0:
                res.append('L')
            else:
                res.append('.')
                
        return "".join(res)