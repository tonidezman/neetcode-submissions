from collections import Counter
class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        start_val = min(nums)
        counter = Counter(nums)
        for i in range(start_val, start_val+len(nums)):
            if counter[i] != 1:
                return False
        return True

