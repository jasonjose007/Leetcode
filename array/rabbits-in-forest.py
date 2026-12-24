# Rabbits in Forest
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Hash Table, Math, Greedy

"""
This algorithm groups rabbits that gave the same answer and calculates the minimum number of color groups needed to account for them, since a rabbit stating $x$ implies its color group has a size of $x + 1$. It uses a hash map to count the frequencies of each answer, determining the number of groups via ceiling division and multiplying by the group size to find the total minimum rabbits. The time complexity is $O(N)$ and the space complexity is $O(N)$, where $N$ is the number of elements in the input list.
"""

import math
from collections import Counter

class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        count = Counter(answers)
        ans = 0
        for x, c in count.items():
            group_size = x + 1
            num_groups = math.ceil(c / group_size)
            ans += num_groups * group_size
        return ans