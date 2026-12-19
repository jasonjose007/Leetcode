# Reverse Vowels of a String
# Platform: LeetCode
# Difficulty: Easy
# Topics: Two Pointers, String

"""
This solution uses a **two-pointer approach**, where one pointer starts at the beginning and the other at the end of the string, moving inward to find and swap vowels. The algorithm achieves an **$O(N)$ time complexity** by scanning the string at most once, and an **$O(N)$ space complexity** because strings in Python are immutable and must be converted into a mutable list of characters.
"""

class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        chars = list(s)
        left, right = 0, len(chars) - 1
        
        while left < right:
            while left < right and chars[left] not in vowels:
                left += 1
            while left < right and chars[right] not in vowels:
                right -= 1
            
            if left < right:
                chars[left], chars[right] = chars[right], chars[left]
                left += 1
                right -= 1
                
        return "".join(chars)