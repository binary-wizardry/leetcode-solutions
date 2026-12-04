class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i = 0
        for i in range(len(s) // 2 + 1):
            if s[i] == s[~i]:
                return i
        return -1
