class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for n in operations:
            try:
                stack.append(int(n))
            except: 
                if n == "D":
                    first = stack.pop()
                    stack.append(first)
                    stack.append(first * 2)

                elif n == 'C':
                    stack.pop()
                else:
                    first = stack.pop()
                    second = stack.pop()
                    stack.append(second)
                    stack.append(first)
                    stack.append(second + first)


        return sum(stack)