class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        for i in range(len(nums) - 1):
            min_num = max_num = nums[i]
            for j in range(i + 1, len(nums)):
                if nums[j] < min_num:
                    min_num = nums[j]
                elif nums[j] > max_num:
                    max_num = nums[j]
                ans += max_num - min_num
        return ans