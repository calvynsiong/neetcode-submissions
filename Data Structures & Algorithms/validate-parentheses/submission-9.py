class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for char in s:
            if char == '[' or char == '{' or char == '(':
                stack.append(char)
                continue
            elif len(stack) == 0: return False
            top = stack.pop()
            print(top,char)
            if char == ']' and top != '[': return False
            elif char == '}' and top != '{': return False
            elif char == ')' and top != '(': return False

        print(len(stack))
        return len(stack) == 0
        