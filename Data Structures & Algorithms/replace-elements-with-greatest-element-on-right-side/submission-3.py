class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        mr = -1
        i = len(arr) - 1

        while i > -1:
            temp = arr[i]
            arr[i] = mr
            if temp > mr:
                mr = temp
            i -= 1
        return arr
