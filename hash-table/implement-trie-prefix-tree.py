# Implement Trie (Prefix Tree)
# Platform: LeetCode
# Difficulty: Medium
# Topics: Hash Table, String, Design, Trie

"""
This solution uses a tree-based data structure where each node contains a dictionary of child characters and a boolean flag (`is_end`) to mark the completion of a word. To insert or search for a word (or prefix), the algorithm traverses the trie character by character from the root, creating new nodes when necessary during insertion or returning `False` if a character is missing during searches. The time complexity for all operations (`insert`, `search`, and `startsWith`) is $O(m)$, and the space complexity is $O(n \cdot m)$, where $m$ is the length of the word/prefix and $n$ is the total number of inserted words.
"""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for char in word:
            if char not in curr.children:
                curr.children[char] = TrieNode()
            curr = curr.children[char]
        curr.is_end = True

    def search(self, word: str) -> bool:
        curr = self.root
        for char in word:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return curr.is_end

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for char in prefix:
            if char not in curr.children:
                return False
            curr = curr.children[char]
        return True