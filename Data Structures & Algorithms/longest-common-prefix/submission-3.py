class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        if not strs:
            return ""

        letters = list(strs[0])
        count = None

        for word in strs:
            temp = 0 
            for n in range(len(word)):
                if  n >= len(letters):
                    break
                if word[n] == letters[n]:
                    temp += 1
                else:
                    break
            if count == None:
                count = temp
            else: 
                count = min(temp, count)
        
        s = ''

        for p in range(count):
            s += letters[p]
        
        return s

