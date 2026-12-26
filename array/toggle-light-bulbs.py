# Toggle Light Bulbs
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, Hash Table, Sorting, Simulation

"""
This solution uses a boolean array of fixed size (101) to track the on/off state of each light bulb, initializing all to `False` (off). It then iterates through the given list of bulb indices, flipping the boolean state of each targeted bulb. Finally, it uses a list comprehension to collect and return the indices of all bulbs that remain in the `True` (on) state. 

* **Time Complexity:** $O(N)$, where $N$ is the number of elements in the `bulbs` list, because it iterates through the input once and then scans the fixed-size array of 100 elements.
* **Space Complexity:** $O(1)$, since the state array requires a constant amount of memory regardless of the input size.
"""

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = [False] * 101
        for b in bulbs:
            state[b] = not state[b]
        return [i for i in range(1, 101) if state[i]]