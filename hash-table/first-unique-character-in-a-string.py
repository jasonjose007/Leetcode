# First Unique Character in a String
# Platform: LeetCode
# Difficulty: Easy
# Topics: Hash Table, String, Queue, Counting

"""
This solution uses a hash map (dictionary) to first count the frequency of each character in the string by iterating through it once. Then, it iterates through the string a second time to find and return the index of the first character that has a frequency count of 1, returning -1 if none exist. The time complexity is $O(n)$ and the space complexity is $O(1)$ since the alphabet size is fixed (at most 26 English letters).
"""

class Solution:
    def firstUniqChar(self, s: str) -> int:
        count = {}
        for char in s:
            count[char] = count.get(char, 0) + 1
        
        for i, char in enumerate(s):
            if count[char] == 1:
                return i
                
        return -1