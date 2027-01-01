# Permutation in String
# Platform: LeetCode
# Difficulty: Medium
# Topics: Hash Table, Two Pointers, String, Sliding Window

"""
This solution uses a **sliding window** approach combined with frequency arrays to check if any permutation of `s1` exists as a substring in `s2`. It maintains a fixed-size window equal to the length of `s1`, sliding it across `s2` by adding the incoming character's frequency and removing the outgoing character's frequency. The algorithm runs in **$O(N)$ time complexity** (where $N$ is the length of `s2`) and **$O(1)$ space complexity**, since the frequency arrays are of a constant size (26 for the English alphabet).
"""

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        len1, len2 = len(s1), len(s2)
        if len1 > len2:
            return False
        
        s1_count = [0] * 26
        s2_count = [0] * 26
        
        for i in range(len1):
            s1_count[ord(s1[i]) - ord('a')] += 1
            s2_count[ord(s2[i]) - ord('a')] += 1
            
        if s1_count == s2_count:
            return True
            
        for i in range(len1, len2):
            s2_count[ord(s2[i]) - ord('a')] += 1
            s2_count[ord(s2[i - len1]) - ord('a')] -= 1
            
            if s1_count == s2_count:
                return True
                
        return False