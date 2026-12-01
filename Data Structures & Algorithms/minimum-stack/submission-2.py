class MinStack:
    ABS_MIN = -1<<31-1
    def __init__(self):
        self.stack = []
        self.minimum = self.ABS_MIN

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val < self.minimum:
            self.minimum = self.ABS_MIN

    def pop(self) -> None:
        if self.stack.pop() == self.minimum:
            self.minimum = self.ABS_MIN

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        if self.minimum > self.ABS_MIN:
            return self.minimum
        else:
            self.minimum = min(self.stack)
        return self.minimum