class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        arr = []

        for _ in range(2):
            for n in nums:
                arr.append(n)

        return arr