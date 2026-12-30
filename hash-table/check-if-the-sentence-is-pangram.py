# Check if the Sentence Is Pangram
# Platform: LeetCode
# Difficulty: Easy
# Topics: Hash Table, String

"""
This solution checks if a sentence is a pangram by converting the string into a Python `set`, which automatically removes any duplicate characters. It then compares the length of this set to 26, returning `True` if all letters of the alphabet are present. The time complexity is $O(n)$ (where $n$ is the length of the sentence) to iterate through the string and build the set, and the space complexity is $O(1)$ since the set can contain at most 26 English letters.
"""

class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        return len(set(sentence)) == 26