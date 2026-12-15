# Second Largest Digit in a String
# Platform: LeetCode
# Difficulty: Easy
# Topics: Hash Table, String

"""
This solution extracts all unique numeric characters from the string by iterating through it and storing them in a set. It then sorts these unique digits in descending order and returns the second element if it exists, or `-1` if fewer than two distinct digits were found. The time complexity is $O(N)$ (where $N$ is the length of the string) to traverse the string and $O(1)$ to sort since there are at most 10 possible digits, resulting in a constant $O(1)$ space complexity.
"""

class Solution:
    def secondHighest(self, s: str) -> int:
        digits = set()
        for char in s:
            if char.isdigit():
                digits.add(int(char))
        
        sorted_digits = sorted(list(digits), reverse=True)
        if len(sorted_digits) < 2:
            return -1
        return sorted_digits[1]