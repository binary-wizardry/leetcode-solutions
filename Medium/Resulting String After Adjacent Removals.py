class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for char in s:
            if stack:
                prev = stack[-1]
                if abs(ord(char) - ord(prev)) == 1 or prev + char in ('za', 'az'):
                    stack.pop()
                    continue
            stack.append(char)
        return ''.join(stack)
