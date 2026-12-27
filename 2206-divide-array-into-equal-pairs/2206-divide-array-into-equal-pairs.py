class Solution:
    def divideArray(self, nums: list[int]) -> bool:
        freq = {}

        for num in range(len(nums)):
            freq[nums[num]] = freq.get(nums[num],0) + 1

        for count in freq.values():
            if count % 2 != 0:
                return False

        return True