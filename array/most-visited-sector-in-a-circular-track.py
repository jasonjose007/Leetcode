# Most Visited Sector in  a Circular Track
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Simulation

"""
This algorithm solves the problem mathematically by observing that sectors are visited in complete laps plus a final partial lap, meaning all intermediate sectors cancel out except for the overall starting and ending points. Thus, it simply compares the first and last elements of the `rounds` array and returns the inclusive range between them, wrapping around through sector 1 if the end point precedes the start point. The time and space complexity are both $O(n)$ to generate and store the resulting list of sectors.
"""

class Solution:
    def mostVisited(self, n: int, rounds: list[int]) -> list[int]:
        start = rounds[0]
        end = rounds[-1]
        if start <= end:
            return list(range(start, end + 1))
        else:
            return list(range(1, end + 1)) + list(range(start, n + 1))