class MyQueue:

    def __init__(self):
        self.in_stack=[]
        self.out_stack=[]
        

    def push(self, x: int) -> None:
        self.in_stack.append(x)

    def pop(self) -> int:
        if self.out_stack:
            return self.out_stack.pop()
        else:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
            
            return self.out_stack.pop()
        
    def peek(self) -> int:
        if self.out_stack:
            return self.out_stack[-1]
        else:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
                
            return self.out_stack[-1]

    def empty(self) -> bool:
        return not self.in_stack and not self.out_stack