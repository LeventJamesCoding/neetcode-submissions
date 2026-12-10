class Solution:
    def isValid(self, s: str) -> bool:
        dictionary = {
            '[': ']',
            '{': '}',
            '(': ')'
        }
        
        stack = []
        
        open_brackets = set(['[', '(', '{'])
        close_brackets = set([']', '}', ')'])

        for char in s:
            if char in open_brackets:
                stack.append(char)
            elif char in close_brackets:
                if not stack:
                    return False
                last_open_bracket = stack[-1] 
                
                if dictionary[last_open_bracket] == char:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0