class MinStack:

    def __init__(self):
        self.stack=[]
        self.min_stack=[]


    def push(self, value: int) -> None:
        self.stack.append(value)
        if self.min_stack:
            top=self.min_stack[-1]
            min_value=min(value,top)
            self.min_stack.append(min_value)
        else:
            self.min_stack.append(value)

    def pop(self) -> None:
        self.stack.pop()

        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
