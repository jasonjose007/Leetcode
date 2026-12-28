# Exclusive Time of Functions
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Stack

"""
This solution uses a **stack-based simulation** to track nested function calls, maintaining the currently executing functions and updating their exclusive execution times whenever a function starts or ends. By keeping track of the `prev_time`, it calculates the elapsed time for the top function on the stack before adding a new function or popping a completed one. The algorithm operates in **$O(L)$ time complexity** (where $L$ is the number of logs) and **$O(N)$ space complexity** (where $N$ is the number of functions) to store the stack and result array.
"""

class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        res = [0] * n
        stack = []
        prev_time = 0
        
        for log in logs:
            parts = log.split(':')
            func_id = int(parts[0])
            status = parts[1]
            time = int(parts[2])
            
            if status == 'start':
                if stack:
                    res[stack[-1]] += time - prev_time
                stack.append(func_id)
                prev_time = time
            else:
                func_id = stack.pop()
                res[func_id] += time - prev_time + 1
                prev_time = time + 1
                
        return res