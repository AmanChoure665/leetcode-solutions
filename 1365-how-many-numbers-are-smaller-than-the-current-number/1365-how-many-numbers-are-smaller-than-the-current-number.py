class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        sorted_nums = sorted(nums)
        result = []
        positions = {}

        for i, num in enumerate(sorted_nums):
            if num not in positions:
                positions[num] = i

        for num in nums:
            result.append(positions[num])
        return result