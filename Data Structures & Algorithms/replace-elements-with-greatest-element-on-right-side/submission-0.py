class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        currMax = arr[-1]
        arr[-1] = -1
        for i in range(len(arr)-2,-1,-1):
            tmp = max(arr[i], currMax)
            arr[i] = currMax
            currMax = tmp
        return arr


        
"""
[2,4,5,3,1,2]
 
"""