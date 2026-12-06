class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}

        for s in strs:
            tmp = s
            s1 = "".join(sorted(list(s)))
           

            if s1 in dic:
                dic[s1].append(tmp)
            else:
                dic[s1] = [tmp]
        
        arr = []

        for val in dic.values():
            arr.append(val)
        
        return arr
