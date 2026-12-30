class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        maxi = arr[-1]

        arr[-1] = -1

        pos = len(arr) - 2

        while not pos < 0:
            prev = arr[pos]

            arr[pos] = maxi 

            maxi = max(prev, maxi)

            pos -= 1

        return arr


