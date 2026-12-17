# Number of Students Unable to Eat Lunch
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Stack, Queue, Simulation

"""
This solution counts the total number of students preferring each sandwich type and iterates through the sandwich stack to decrement the available counts whenever a matching student is found. If it encounters a sandwich type that no remaining student wants, the process stops, and the sum of the leftover counts is returned as the students unable to eat. The algorithm runs in $O(N)$ time and $O(1)$ space, where $N$ is the number of students (since the hash map stores at most two key-value pairs).
"""

from collections import Counter

class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        counts = Counter(students)
        for sandwich in sandwiches:
            if counts[sandwich] > 0:
                counts[sandwich] -= 1
            else:
                break
        return counts[0] + counts[1]