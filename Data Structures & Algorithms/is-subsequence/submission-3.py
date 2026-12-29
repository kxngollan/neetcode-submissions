class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        sp = 0

        for i in range(len(t)):
            try:
                if t[i] == s[sp]:
                    sp += 1
            except:
                return True




        return sp == len(s)