# Reformat Phone Number
# Platform: LeetCode
# Difficulty: Easy
# Topics: String

"""
This solution first extracts all digits from the input string and iterates through them to group them into blocks of three as long as more than four digits remain. It then handles the final remaining 2, 3, or 4 digits with specific edge-case logic before joining all the blocks together with hyphens. The time complexity is $O(N)$ and the space complexity is $O(N)$ (where $N$ is the length of the input string), as it processes the digits and builds the result linearly.
"""

class Solution:
    def reformatNumber(self, number: str) -> str:
        digits = [c for c in number if c.isdigit()]
        n = len(digits)
        ans = []
        i = 0
        while n - i > 4:
            ans.append("".join(digits[i:i+3]))
            i += 3
        
        rem = n - i
        if rem == 4:
            ans.append("".join(digits[i:i+2]))
            ans.append("".join(digits[i+2:i+4]))
        elif rem > 0:
            ans.append("".join(digits[i:i+rem]))
            
        return "-".join(ans)