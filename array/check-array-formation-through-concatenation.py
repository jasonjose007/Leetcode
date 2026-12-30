# Check Array Formation Through Concatenation
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Hash Table

"""
This solution uses a hash map (`piece_map`) to index each allowed sub-array (`piece`) by its starting element for $O(1)$ lookups. It then iterates through the main array `arr`, matching and consuming elements against the corresponding pieces sequentially to verify if exact reconstruction is possible. The time complexity is $O(N)$ and the space complexity is $O(P)$, where $N$ is the length of `arr` and $P$ is the number of elements across all pieces.
"""

class Solution:
    def canFormArray(self, arr: list[int], pieces: list[list[int]]) -> bool:
        piece_map = {p[0]: p for p in pieces}
        i = 0
        while i < len(arr):
            if arr[i] not in piece_map:
                return False
            piece = piece_map[arr[i]]
            for val in piece:
                if i >= len(arr) or arr[i] != val:
                    return False
                i += 1
        return True