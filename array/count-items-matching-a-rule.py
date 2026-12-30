# Count Items Matching a Rule
# Platform: LeetCode
# Difficulty: Easy
# Topics: Array, String

"""
This solution first maps the given `ruleKey` to its corresponding column index (`0` for type, `1` for color, and `2` for name). It then iterates through each item in the list, using a generator expression to count how many items have a value at that index matching the `ruleKey`. The time complexity is $O(N)$ (where $N$ is the number of items), as it iterates through the list once, and the space complexity is $O(1)$ since it only uses a few variables for tracking.
"""

class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        idx = 0 if ruleKey == "type" else (1 if ruleKey == "color" else 2)
        return sum(1 for item in items if item[idx] == ruleValue)