class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for n in operations:
            try:
                stack.append(int(n))
            except: 
                if n == "D":
                    stack.append(stack[len(stack) - 1] * 2)
                elif n == 'C':
                    stack.pop()
                else:
                    stack.append(stack[len(stack) - 1] + stack[len(stack) - 2])

        return sum(stack)