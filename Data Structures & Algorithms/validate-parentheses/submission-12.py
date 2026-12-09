class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pair = {")": "(", "]": "[", "}": "{"}

        for i in s:
            if i in "([{":
                stack.append(i)
            else:
                if not stack: return False
                if stack[-1] != pair[i]: return False
                stack.pop()

        return True if not stack else False