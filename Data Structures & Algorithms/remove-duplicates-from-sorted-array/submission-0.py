class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        s = set()

        count = 0

        while len(nums) > count:
            n = nums[count]
            try:
                if n in s:
                    print('popped',count, n)
                    nums.pop(count)
                    continue
                else:
                    print('added',count, n)
                    s.add(n)
                    count += 1
            except:
                print(count)
                break
        return len(s)