# Car Fleet
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Stack, Sorting, Monotonic Stack

"""
This solution uses a greedy approach by first sorting the cars in reverse order based on their starting positions (closest to the target first). It then iterates through the sorted cars, calculating each one's time to reach the target, and counts a new fleet whenever a car's time to the target is strictly greater than the preceding fleet's time. The time complexity is $O(N \log N)$ due to sorting the cars, and the space complexity is $O(N)$ to store the paired car data.
"""

class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        fleets = 0
        current_time = 0
        for p, s in cars:
            time = (target - p) / s
            if time > current_time:
                fleets += 1
                current_time = time
        return fleets