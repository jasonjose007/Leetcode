# UTF-8 Validation
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Bit Manipulation

"""
This solution iterates through each integer in the dataset, using bitwise operations to track the expected number of continuation bytes based on the leading bits of the current byte. For subsequent bytes, it verifies that they start with the required `10` binary prefix and decrements the remaining byte count accordingly. The algorithm runs in **O(n)** time complexity—where $n$ is the number of elements in `data`—and uses **O(1)** auxiliary space.
"""

class Solution:
    def validUtf8(self, data: list[int]) -> bool:
        remaining_bytes = 0
        
        for num in data:
            byte = num & 0xFF
            
            if remaining_bytes == 0:
                if (byte >> 7) == 0:
                    remaining_bytes = 0
                elif (byte >> 5) == 0b110:
                    remaining_bytes = 1
                elif (byte >> 4) == 0b1110:
                    remaining_bytes = 2
                elif (byte >> 3) == 0b11110:
                    remaining_bytes = 3
                else:
                    return False
            else:
                if (byte >> 6) != 0b10:
                    return False
                remaining_bytes -= 1
                
        return remaining_bytes == 0