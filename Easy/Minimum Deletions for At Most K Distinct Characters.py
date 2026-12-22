class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26
        for char in s:
            freq[ord(char) - ord('a')] += 1
        
        return sum(sorted(freq)[:-k])
