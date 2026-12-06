class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}

        for i in range(len(nums)):
            n = nums[i]

            t = target - n

            if t in dic:
                return [dic[t], i]
            else: 
                dic[n] = i