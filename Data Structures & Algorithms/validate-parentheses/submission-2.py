class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for p in s: 
            if p in ['{', '(','[']:
                stack.append(p)
            else:
                if not stack:
                    return False 
                comp = stack.pop() 
                if p == ')' and comp == '(': 
                    continue
                elif p == ']' and comp == '[': 
                    continue
                elif p == '}' and comp == '{': 
                    continue
                else: 
                    return False
        return not stack