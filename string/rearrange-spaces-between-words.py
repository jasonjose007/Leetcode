# Rearrange Spaces Between Words
# Platform: LeetCode
# Difficulty: Easy
# Topics: String

"""
This algorithm first counts the total spaces and extracts the words from the text using `split()`, handling the edge case of a single word separately. It then evenly distributes the spaces between the words using integer division, appending any leftover remainder spaces to the very end of the reconstructed string. The time and space complexities are both $\mathcal{O}(N)$, where $N$ is the length of the input string, due to iterating through the text to count spaces and storing the resulting words and characters.
"""

class Solution:
    def reorderSpaces(self, text: str) -> str:
        words = text.split()
        total_spaces = text.count(' ')
        num_words = len(words)
        
        if num_words == 1:
            return words[0] + ' ' * total_spaces
            
        spaces_between = total_spaces // (num_words - 1)
        extra_spaces = total_spaces % (num_words - 1)
        
        return (' ' * spaces_between).join(words) + ' ' * extra_spaces