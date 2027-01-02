# Check If a Word Occurs As a Prefix of Any Word in a Sentence
# Platform: LeetCode
# Difficulty: Easy
# Topics: Two Pointers, String, String Matching

"""
This solution splits the sentence into a list of individual words and iterates through them using `enumerate` to check if any word starts with the `searchWord` using the `startswith()` method. The first word meeting this condition returns its 1-based index, while a failure to find a match results in returning -1. The time complexity is $O(N \times M)$ and the space complexity is $O(N)$, where $N$ is the length of the sentence (number of words) and $M$ is the length of the search word.
"""

class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        words = sentence.split()
        for i, word in enumerate(words):
            if word.startswith(searchWord):
                return i + 1
        return -1