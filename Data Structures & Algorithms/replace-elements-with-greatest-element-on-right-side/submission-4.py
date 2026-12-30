class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        mr = -1
        i = len(arr) - 1

        for i in range(len(arr) -1, -1, -1):
            temp = arr[i]
            arr[i] = mr
            if temp > mr:
                mr = temp
        return arr
