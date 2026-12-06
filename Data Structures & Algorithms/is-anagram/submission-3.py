class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sDic = {}

        if len(s) != len(t):
            return False

        for l in s:
            if l in sDic:
                sDic[l] += 1
            else:
                sDic[l] = 1
        
        for lt in t:
            if lt in sDic:
                sDic[lt] -= 1
                if sDic[lt] == 0:
                    del sDic[lt]
            else:
                return False

        return True