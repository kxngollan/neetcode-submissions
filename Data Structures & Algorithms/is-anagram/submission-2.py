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
        print(sDic)
        for lt in t:
            print(lt)
            if lt in sDic:
                print(lt)
                sDic[lt] -= 1
                if sDic[lt] == 0:
                    del sDic[lt]
            else:
                return False

        return True