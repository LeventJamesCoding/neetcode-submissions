class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for element in tokens:
            if element == '+':
                stack.append(stack.pop() + stack.pop())
            elif element == '-':
                n1, n2 = stack.pop(), stack.pop()
                stack.append(n2 - n1)
            elif element == '*':
                stack.append(stack.pop() * stack.pop())
            elif element == '/':
                n1, n2 = stack.pop(), stack.pop()
                stack.append(int(n2 / n1))
            else:
                stack.append(int(element))

        return stack[0]