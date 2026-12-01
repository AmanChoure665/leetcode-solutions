class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        ele_sum = sum(nums)
        digi_sum = 0
        for i in nums:
            while i != 0:
                digi_sum += i % 10
                i = i // 10
        return abs(ele_sum - digi_sum)