class Solution:
    def replaceDigits(self, s: str) -> str:
        result = []
        for c in s:
            if c.isalpha():
                prev = c
                result.append(c)
            else:
                result.append(chr(ord(prev) + int(c)))
        return ''.join(result)
