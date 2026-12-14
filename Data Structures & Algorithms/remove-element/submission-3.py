class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        place = 0
        for n in nums: 
            if n != val:
                nums[place] = n
                place += 1

        return place

        