# Card Flipping Game
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Hash Table

"""
This solution first identifies all numbers that appear on both the front and back of the same card and stores them in a `same` set, since these numbers can never be hidden. It then iterates through all numbers in both `fronts` and `backs`, finding the minimum value that is not present in the `same` set. The time complexity is $O(N)$ and the space complexity is $O(N)$, where $N$ is the number of cards.
"""

class Solution:
    def flipgame(self, fronts: list[int], backs: list[int]) -> int:
        same = set()
        for f, b in zip(fronts, backs):
            if f == b:
                same.add(f)
        
        ans = 3000
        for f in fronts:
            if f not in same and f < ans:
                ans = f
        for b in backs:
            if b not in same and b < ans:
                ans = b
                
        return ans if ans != 3000 else 0