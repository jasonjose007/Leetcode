# Majority Element II
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Hash Table, Sorting, Counting, Boyer–Moore Majority Vote Algorithm

"""
This solution uses **Boyer-Moore Majority Vote Algorithm** variant, which finds up to two potential majority candidates by maintaining two candidate counters and cancelling them out when encountering different elements. Afterward, it verifies if these candidates actually appear more than $\lfloor n/3 \rfloor$ times in the array. The algorithm runs in **$O(n)$ time complexity** due to the linear scan and frequency checks, and requires **$O(1)$ space complexity** since it only uses a few variables for counting and storing candidates.
"""

class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        if not nums:
            return []
        
        count1, count2 = 0, 0
        candidate1, candidate2 = None, None
        
        for n in nums:
            if candidate1 == n:
                count1 += 1
            elif candidate2 == n:
                count2 += 1
            elif count1 == 0:
                candidate1 = n
                count1 = 1
            elif count2 == 0:
                candidate2 = n
                count2 = 1
            else:
                count1 -= 1
                count2 -= 1
                
        result = []
        n = len(nums)
        for c in [candidate1, candidate2]:
            if c is not None and nums.count(c) > n // 3:
                if c not in result:
                    result.append(c)
                    
        return result