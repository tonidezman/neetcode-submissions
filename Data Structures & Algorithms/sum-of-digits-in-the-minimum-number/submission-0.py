class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        min_num = min(nums)
        res = 0
        for c in str(min_num):
            res += int(c)
        return 1 if res % 2 == 0 else 0