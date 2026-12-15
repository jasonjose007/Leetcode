# Different Ways to Add Parentheses
# Platform: LeetCode
# Difficulty: Medium
# Topics: Math, String, Dynamic Programming, Recursion, Memoization, Bracket Sequences

"""
This solution uses a **divide-and-conquer** approach with **memoization**, recursively splitting the expression at every operator into left and right sub-expressions. It then computes all possible results for both sides and combines them using the current operator, storing subproblem results in a hash map to avoid redundant calculations. Due to the overlapping subproblems and the number of ways to parenthesize a sequence (related to Catalan numbers), the time and space complexity are both exponential, specifically **$O(4^n / \sqrt{n})$** where $n$ is the number of operators in the expression.
"""

class Solution:
    def diffWaysToCompute(self, expression: str) -> list[int]:
        memo = {}

        def compute(s: str) -> list[int]:
            if s in memo:
                return memo[s]
            
            res = []
            for i, char in enumerate(s):
                if char in "+-*":
                    left = compute(s[:i])
                    right = compute(s[i+1:])
                    for l in left:
                        for r in right:
                            if char == '+':
                                res.append(l + r)
                            elif char == '-':
                                res.append(l - r)
                            elif char == '*':
                                res.append(l * r)
            
            if not res:
                res.append(int(s))
            
            memo[s] = res
            return res

        return compute(expression)