class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        o = {}

        for i, n in enumerate(nums):
            if n in o:
                if abs(i - o[n]) <= k:
                    return True
                else: 
                    o[n] = i
            else:
                o[n] = i
        return False