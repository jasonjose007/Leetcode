# Peeking Iterator
# Platform: LeetCode
# Difficulty: Medium
# Topics: Array, Design, Iterator

"""
This solution uses a **lookahead (or caching)** approach by maintaining an internal buffer (`_next_element`) that always holds the very next item in the sequence. When `peek()` is called, it simply returns this buffered item without advancing, while `next()` returns it and fetches the subsequent element from the underlying iterator to update the buffer. Both time and space complexity are **$O(1)$** for all operations, as each iterator step is executed at most once and only a single extra variable is stored in memory.
"""

class PeekingIterator:
    def __init__(self, iterator):
        self.iterator = iterator
        self._next_element = None
        self._has_next = False
        if self.iterator.hasNext():
            self._next_element = self.iterator.next()
            self._has_next = True

    def peek(self):
        return self._next_element

    def next(self):
        res = self._next_element
        if self.iterator.hasNext():
            self._next_element = self.iterator.next()
            self._has_next = True
        else:
            self._next_element = None
            self._has_next = False
        return res

    def hasNext(self):
        return self._has_next