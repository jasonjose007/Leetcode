# Minimum Number of Food Buckets to Feed the Hamsters
# Platform: LeetCode
# Difficulty: Medium
# Topics: String, Dynamic Programming, Greedy

"""
This solution uses a **greedy algorithm** that iterates through the string and attempts to feed each hamster by prioritizing placing a food bucket on its right side (`i + 1`), which allows that bucket to potentially feed the next hamster as well and skip ahead by three positions (`i += 3`). If the right side is unavailable, it falls back to placing a bucket on the left side (`i - 1`), returning `-1` if neither adjacent spot is an open space (`'.'`). 

This approach runs in **$O(N)$ time complexity** (where $N$ is the length of the string) since it traverses the string in a single pass, and **$O(1)$ auxiliary space complexity** as it only uses a few variable pointers.
"""

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        ans = 0
        i = 0
        while i < n:
            if hamsters[i] == 'H':
                if i + 1 < n and hamsters[i + 1] == '.':
                    ans += 1
                    i += 3
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    ans += 1
                    i += 1
                else:
                    return -1
            else:
                i += 1
        return ans