class MinStack:

    def __init__(self):
        self.stack = []
        self.minVal = None

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minVal == None:
            self.minVal = val
        else:
            for n in self.stack:
                if n < self.minVal:
                    self.minVal = n
        

    def pop(self) -> None:
        val = self.stack.pop()

        if not self.stack:
            self.minVal = None

        if self.minVal == val:
            self.minVal = self.stack[0]
            for n in self.stack:
                if n < self.minVal:
                    self.minVal = n

    def top(self) -> int:
        return self.stack[len(self.stack) - 1]

    def getMin(self) -> int:
        return self.minVal

        
