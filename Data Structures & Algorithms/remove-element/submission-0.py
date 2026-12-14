class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        place = 0

        while len(nums) > place and nums[place] != "":
            if nums[place] == val:
                nums.pop(place)
                nums.append("")
            else:
                place += 1
        
        return place

        