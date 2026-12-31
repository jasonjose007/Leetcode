# My Calendar II
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Binary Search, Design, Segment Tree, Prefix Sum, Ordered Set

"""
This solution maintains two lists: one for all confirmed bookings and another specifically for intervals where a double booking has already occurred. When a new event arrives, it first checks against the overlap list; if it conflicts with any existing double booking, a triple booking would occur, so it returns `false`. Otherwise, it checks against all single bookings to record any new intersection points into the overlap list, adds the event to the bookings list, and returns `true`. The time complexity is $O(N^2)$ in the worst case (where $N$ is the number of bookings) because each new event must be compared against all previous bookings and overlaps, and the space complexity is $O(N)$ to store the intervals.
"""

class MyCalendarTwo:

    def __init__(self):
        self.overlaps = []
        self.bookings = []

    def book(self, startTime: int, endTime: int) -> bool:
        for s, e in self.overlaps:
            if max(startTime, s) < min(endTime, e):
                return False
        
        for s, e in self.bookings:
            if max(startTime, s) < min(endTime, e):
                self.overlaps.append((max(startTime, s), min(endTime, e)))
                
        self.bookings.append((startTime, endTime))
        return True