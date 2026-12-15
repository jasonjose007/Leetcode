# Number of Equivalent Domino Pairs
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Hash Table, Counting

"""
This algorithm standardizes each domino by ordering its numbers so that the smaller value comes first (e.g., `(b, a)` becomes `(a, b)`), and then uses a hash map to count the occurrences of each unique domino. As it iterates through the list, it adds the current count of matching previous dominoes to the total answer and increments their frequency. The time complexity is $O(N)$ and the space complexity is $O(N)$, where $N$ is the number of dominoes.
"""

class Solution:
    def numEquivDominoPairs(self, dominoes: list[list[int]]) -> int:
        count = {}
        ans = 0
        for a, b in dominoes:
            key = (a, b) if a < b else (b, a)
            if key in count:
                ans += count[key]
                count[key] += 1
            else:
                count[key] = 1
        return ans