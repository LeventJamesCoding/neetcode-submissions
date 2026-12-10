class MinStack:
    def __init__(self):
        self.main_stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        if len(self.min_stack) == 0 or val <= self.min_stack[-1]:
           self.min_stack.append(val)

        self.main_stack.append(val) 

    def pop(self) -> None:
        if len(self.main_stack) == 0: return 

        poppedvalue = self.main_stack.pop()
        if self.min_stack[-1] == poppedvalue:
            self.min_stack.pop()

    def top(self) -> int:
        return self.main_stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
