class MyQueue:

    def __init__(self):
        self.adding_stack = []
        self.removing_stack = []

    def push(self, x: int) -> None:
        self.adding_stack.append(x)

    def pop(self) -> int:
        if self.removing_stack:
            return self.removing_stack.pop()
        while self.adding_stack:
            self.removing_stack.append(self.adding_stack.pop())
        return self.removing_stack.pop()

    def peek(self) -> int:
        if self.removing_stack:
            return self.removing_stack[-1]
        while self.adding_stack:
            self.removing_stack.append(self.adding_stack.pop())
        return self.removing_stack[-1]

    def empty(self) -> bool:
        return not self.adding_stack and not self.removing_stack
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()