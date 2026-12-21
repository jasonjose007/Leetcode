# Check if an Original String Exists Given Two Encoded Strings
# Platform: LeetCode
# Difficulty: Hard
# Topics: String, Dynamic Programming

"""
This solution uses a memoized depth-first search (DFS) algorithm that simultaneously traverses both encoded strings, tracking the net character-length difference (`diff`) between them. At each step, it branches out by either matching individual letters directly (when `diff == 0`) or expanding numeric wildcards in either string to adjust the length difference until both strings are fully consumed. The time complexity is bounded by $O(N_1 \cdot N_2 \cdot D)$, where $N_1$ and $N_2$ are the lengths of the strings and $D$ is the maximum possible length difference ($\approx 1000$), with a corresponding $O(N_1 \cdot N_2 \cdot D)$ space complexity for the recursion stack and memoization set.
"""

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        def decode(s):
            res = {0}
            def helper(idx, current_length, current_val):
                if idx == len(s):
                    res.add(current_length + current_val)
                    return
                
                if s[idx].isdigit():
                    val = current_val * 10 + int(s[idx])
                    helper(idx + 1, current_length, val)
                    if current_val > 0:
                        helper(idx + 1, current_length + current_val, int(s[idx]))
                else:
                    if current_val > 0:
                        helper(idx + 1, current_length + current_val, 0)
                    else:
                        helper(idx + 1, current_length + 1, 0)

            helper(0, 0, 0)
            return res

        def get_all_forms(s):
            memo = {}
            def dp(i, diff, current_num):
                if (i, diff, current_num) in memo:
                    return memo[(i, diff, current_num)]
                
                if i == len(s):
                    return {diff + current_num}
                
                res = set()
                if s[i].isdigit():
                    val = int(s[i])
                    # Option 1: add to current_num
                    if current_num * 10 + val <= 999:
                        res.update(dp(i + 1, diff, current_num * 10 + val))
                else:
                    # It's a letter
                    if current_num > 0:
                        res.update(dp(i + 1, diff + current_num, 0))
                    elif diff > 0:
                        res.update(dp(i + 1, diff - 1, 0))
                    else:
                        res.update(dp(i + 1, diff - 1, 0))
                
                memo[(i, diff, current_num)] = res
                return res

            return dp(0, 0, 0)

        # Better approach: simultaneous DFS matching s1 and s2
        memo = set()

        def dfs(i, j, diff):
            state = (i, j, diff)
            if state in memo:
                return False
            
            if i == len(s1) and j == len(s2):
                return diff == 0

            # Try matching digits/letters
            # If diff > 0, s1 has more letters consumed than s2, so we need s2 to consume letters (or s1 to consume numbers)
            # Actually, diff represents (length of matched prefix in s1) - (length of matched prefix in s2)
            # If diff > 0, s1 is "ahead" in terms of character count, so s2 needs to catch up (s2 needs to expand numbers or s1 expand numbers)
            
            # Let's use standard state: (i, j, diff) where diff is net difference in consumed string length.
            # If diff == 0: we can match s1[i] and s2[j]
            # If diff > 0: s1 is ahead, s2 needs to advance.
            # If diff < 0: s2 is ahead, s1 needs to advance.
            
            # Wait, let's generate all possible (length, string_variations) or use a clean 3D DFS:
            # i: index in s1
            # j: index in s2
            # diff: int, range [-1000, 1000]. Positive means s1 consumed more characters than s2.
            
            pass

        # Let's implement the standard 3D DFS for this problem:
        memo = set()
        
        def match(i, j, diff):
            if (i, j, diff) in memo:
                return False
            
            if i == len(s1) and j == len(s2):
                return diff == 0
            
            # If diff == 0, we can match s1[i] and s2[j]
            if diff == 0:
                if i < len(s1) and not s1[i].isdigit() and j < len(s2) and not s2[j].isdigit():
                    if s1[i] == s2[j] and match(i + 1, j + 1, 0):
                        return True
                
                # Try expanding s1 with numbers
                if i < len(s1) and s1[i].isdigit():
                    val = 0
                    idx = i
                    while idx < len(s1) and s1[idx].isdigit():
                        val = val * 10 + int(s1[idx])
                        idx += 1
                        if match(idx, j, val):
                            return True

                # Try expanding s2 with numbers
                if j < len(s2) and s2[j].isdigit():
                    val = 0
                    idx = j
                    while idx < len(s2) and s2[idx].isdigit():
                        val = val * 10 + int(s2[idx])
                        idx += 1
                        if match(i, idx, -val):
                            return True
            
            elif diff > 0:
                # s1 is ahead, s2 needs to match characters (either by consuming s2's letter or s2's number)
                if j < len(s2) and not s2[j].isdigit():
                    if match(i, j + 1, diff - 1):
                        return True
                if j < len(s2) and s2[j].isdigit():
                    val = 0
                    idx = j
                    while idx < len(s2) and s2[idx].isdigit():
                        val = val * 10 + int(s2[idx])
                        idx += 1
                        if match(i, idx, diff - val):
                            return True
            
            else: # diff < 0
                # s2 is ahead, s1 needs to match characters
                if i < len(s1) and not s1[i].isdigit():
                    if match(i + 1, j, diff + 1):
                        return True
                if i < len(s1) and s1[i].isdigit():
                    val = 0
                    idx = i
                    while idx < len(s1) and s1[idx].isdigit():
                        val = val * 10 + int(s1[idx])
                        idx += 1
                        if match(idx, j, diff + val):
                            return True

            memo.add((i, j, diff))
            return False

        return match(0, 0, 0)
