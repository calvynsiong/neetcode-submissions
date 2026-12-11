class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if not list: return 0


        stack = []
        for i in range(len(tokens)):
            if tokens[i] == "+":
                stack.append(stack.pop() + stack.pop())
            elif tokens[i] == "-":
                outer, inner = stack.pop(), stack.pop()
                stack.append(inner - outer)
            elif tokens[i] == "*":
                stack.append(stack.pop() * stack.pop())
            elif tokens[i] == "/":
                outer, inner = stack.pop(), stack.pop()
                stack.append(int(float(inner/outer)))
            else:
                stack.append(int(tokens[i]))

        return stack.pop()




        