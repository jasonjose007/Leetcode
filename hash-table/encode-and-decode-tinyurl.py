# Encode and Decode TinyURL
# Platform: LeetCode
# Difficulty: Medium
# Topics: Hash Table, String, Design, Hash Function

"""
This solution uses an **auto-increment ID counter** combined with an **in-memory hash map** (`url_map`) to store the relationship between URLs. When encoding, it assigns a unique sequential integer to the URL, and when decoding, it retrieves the original URL in $O(1)$ constant time using the hash map. Both the time and space complexities are $O(1)$ per operation for time, and $O(N)$ for space to store the $N$ mapped URLs.
"""

class Codec:
    def __init__(self):
        self.url_map = {}
        self.id_counter = 0

    def encode(self, longUrl: str) -> str:
        self.id_counter += 1
        shortUrl = "http://tinyurl.com/" + str(self.id_counter)
        self.url_map[shortUrl] = longUrl
        return shortUrl

    def decode(self, shortUrl: str) -> str:
        return self.url_map.get(shortUrl, "")