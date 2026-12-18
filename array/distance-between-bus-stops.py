# Distance Between Bus Stops
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array

"""
This solution calculates the total distance of the circular bus route and the clockwise distance between the `start` and `destination` stops, swapping them if necessary to ensure `start` is less than `destination`. It then finds the counterclockwise distance by subtracting the clockwise distance from the total distance, and returns the minimum of the two. The algorithm operates in $O(N)$ time complexity—where $N$ is the number of bus stops—due to the summation operations, and uses $O(N)$ space complexity to store the distance array and slices.
"""

class Solution:
    def distanceBetweenBusStops(self, distance: List[int], start: int, destination: int) -> int:
        if start > destination:
            start, destination = destination, start
        
        clockwise_distance = sum(distance[start:destination])
        total_distance = sum(distance)
        counterclockwise_distance = total_distance - clockwise_distance
        
        return min(clockwise_distance, counterclockwise_distance)