class MinStack:

    def __init__(self):
        self.data = []
        self.minimum = None

    def push(self, val: int) -> None:
        if self.minimum == None:
            self.minimum = val

        self.data.append(val - self.minimum)
        if val - self.minimum < 0:
            self.minimum = val


    def pop(self) -> None:
        popped = self.data.pop()
        if popped < 0:
            self.minimum = self.minimum - popped
        if len(self.data) == 0:
            self.minimum = None
        

    def top(self) -> int:
        val = self.data[len(self.data) - 1]

        if val < 0:
            return self.minimum
        return self.minimum + val

    def getMin(self) -> int:
        return self.minimum
