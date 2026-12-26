# Single Number III
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Bit Manipulation

"""
This algorithm first XORs all numbers together, resulting in the XOR sum of the two unique numbers (since the duplicate numbers cancel out). It then isolates a single set bit (`diff_bit`) from this result to partition all numbers in the array into two groups, guaranteeing that the two unique numbers fall into separate groups. Finally, XORing the numbers within each respective group isolates the two unique answers. 

* **Time Complexity:** $O(n)$, where $n$ is the number of elements in `nums`, as it iterates through the array twice.
* **Space Complexity:** $O(1)$, because it uses a constant amount of extra memory regardless of the input size.
"""

class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xor_all = 0
        for num in nums:
            xor_all ^= num
            
        diff_bit = xor_all & -xor_all
        
        num1, num2 = 0, 0
        for num in nums:
            if num & diff_bit:
                num1 ^= num
            else:
                num2 ^= num
                
        return [num1, num2]