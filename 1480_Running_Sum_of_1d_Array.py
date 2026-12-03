class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        i = 0
        total = 0
        result = []
        for i in range(len(nums)):

            total += nums[i]

            result.append(total)

        return result

