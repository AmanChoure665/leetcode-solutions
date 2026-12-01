class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        ele_sum = 0
        digi_sum = 0
        for i in nums:
            ele_sum += i

            digi_sum += sum(int(j) for j in str(i))
        return abs(ele_sum - digi_sum)