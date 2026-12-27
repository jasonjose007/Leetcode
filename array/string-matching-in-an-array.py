# String Matching in an Array
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, String, String Matching

"""
This solution uses a brute-force search algorithm that compares every string in the array against every other string to check if it appears as a substring. Once a match is found, it adds the string to the result list and moves on to the next word. The time complexity is $O(n^2 \cdot m^2)$, where $n$ is the number of words and $m$ is the maximum word length, while the space complexity is $O(n)$ to store the output.
"""

class Solution:
    def stringMatching(self, words: list[str]) -> list[str]:
        result = []
        for i in range(len(words)):
            for j in range(len(words)):
                if i != j and words[i] in words[j]:
                    result.append(words[i])
                    break
        return result