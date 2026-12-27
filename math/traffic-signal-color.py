# Traffic Signal Color
# Platform: LeetCode
# Difficulty: Easy
# Topics: Math, String, Simulation

"""
This solution uses a simple conditional (if-elif-else) control flow to map specific numerical timer ranges to their corresponding traffic signal colors ("Green", "Orange", "Red", or "Invalid"). Because it only evaluates a fixed number of conditional checks regardless of the input value, the time complexity is $O(1)$ and the space complexity is $O(1)$.
"""

class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"