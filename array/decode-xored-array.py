# Decode XORed Array
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Bit Manipulation

"""
This solution uses the property of the XOR operation—specifically that if $A \oplus B = C$, then $C \oplus B = A$—to iteratively reconstruct the original array. By starting with the given `first` element, it loops through the `encoded` array and XORs each element with the previously decoded value to append the next original number. The algorithm runs in **$O(n)$ time** and requires **$O(n)$ space** to store and return the decoded result of length $n+1$.
"""

class Solution:
    def decode(self, encoded: list[int], first: int) -> list[int]:
        res = [first]
        for x in encoded:
            res.append(res[-1] ^ x)
        return res